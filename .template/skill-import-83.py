"""One-time pinned public-source import for issue 83; never executes source files."""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import time
import urllib.request

ROOT = Path.cwd()
DEST = ROOT / '.agents/skills'
SOURCES = [
    ('pbakaus/impeccable', 'dad8dbb3aac21ad1fa236c110315ef4abece23e8', '.agents/skills/impeccable', 'impeccable', ['LICENSE', 'NOTICE.md']),
    ('mickadesign/fluid-functionalism', 'd5c36065b8a351a3f248b496b03b2bdcef58d682', 'skills/fluid-functionalism', 'fluid-functionalism', ['LICENSE']),
    ('GoogleChrome/modern-web-guidance', '65e7edd67e77420eaf02c5df00fdc0521417d809', 'skills/modern-web-guidance', 'modern-web-guidance', ['LICENSE']),
    ('vercel-labs/agent-skills', '063bee94c3f4df8453406c830b0a7df0f2860278', 'skills/react-best-practices', 'vercel-react-best-practices', []),
] + [
    ('emilkowalski/skills', '2d228630ba1446365f614a108cb8252f1feda202', f'skills/{name}', name, ['LICENSE'])
    for name in ('emil-design-eng', 'animate', 'review-animations', 'apple-design', 'mobile-native', 'animation-performance', 'prototype', 'break-ui')
]


def fetch(url: str) -> bytes:
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={'User-Agent': 'project-template-skill-import/83'})
            with urllib.request.urlopen(request, timeout=45) as response:
                data = response.read(12 * 1024 * 1024 + 1)
            if len(data) > 12 * 1024 * 1024:
                raise ValueError('source response exceeds size bound')
            return data
        except (OSError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(attempt + 1)
    raise AssertionError('unreachable')


def git_hash(data: bytes) -> str:
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def safe_relative(value: str) -> str:
    path = PurePosixPath(value)
    if path.is_absolute() or '..' in path.parts or '\\' in value or str(path) != value:
        raise ValueError(f'unsafe source path: {value}')
    return value


def main() -> None:
    for parent in (ROOT / '.agents', DEST):
        if parent.is_symlink() or not parent.resolve().is_relative_to(ROOT.resolve()):
            raise ValueError('skill discovery parent must be inside the checkout')
    for _, _, _, name, _ in SOURCES:
        if (DEST / name).exists() or (DEST / name).is_symlink():
            raise ValueError(f'refusing to overwrite existing provider: {name}')
    if (DEST / 'manifest.json').exists():
        raise ValueError('refusing to replace an existing import manifest')

    trees = {}
    for repo, ref, _, _, _ in SOURCES:
        if (repo, ref) not in trees:
            data = json.loads(fetch(f'https://api.github.com/repos/{repo}/git/trees/{ref}?recursive=1'))
            if data.get('truncated'):
                raise ValueError(f'truncated source tree: {repo}')
            trees[repo, ref] = {entry['path']: entry for entry in data['tree']}

    manifest = {'version': 1, 'reviewed_on': '2026-10-20', 'packages': {}}
    all_downloads = {}
    selected = {}
    for repo, ref, prefix, name, licenses in SOURCES:
        paths = {}
        for source, entry in trees[repo, ref].items():
            if not source.startswith(prefix + '/') or entry['type'] == 'tree':
                continue
            if entry['type'] != 'blob' or entry['mode'] not in ('100644', '100755'):
                raise ValueError(f'unsupported source object: {repo}/{source}')
            paths[safe_relative(source[len(prefix) + 1:])] = source
        if 'SKILL.md' not in paths:
            raise ValueError(f'missing skill body: {repo}/{prefix}')
        for license_path in licenses:
            entry = trees[repo, ref].get(license_path)
            if not entry or entry['type'] != 'blob':
                raise ValueError(f'missing license/notice: {repo}/{license_path}')
            if license_path in paths and paths[license_path] != license_path:
                raise ValueError('license collision requires manual review')
            paths[license_path] = license_path
        if len(paths) > 500:
            raise ValueError('unexpected package size')
        selected[name] = (repo, ref, prefix, paths)
        for source in paths.values():
            all_downloads[repo, ref, source] = trees[repo, ref][source]

    def load(item):
        (repo, ref, source), entry = item
        content = fetch(f'https://raw.githubusercontent.com/{repo}/{ref}/{source}')
        if git_hash(content) != entry['sha']:
            raise ValueError(f'upstream blob mismatch: {repo}/{source}')
        return (repo, ref, source), content

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        contents = dict(pool.map(load, all_downloads.items()))
    if sum(map(len, contents.values())) > 20 * 1024 * 1024:
        raise ValueError('selected packages exceed import bound')

    staged = {}
    for name, (repo, ref, prefix, paths) in selected.items():
        files = {}
        for relative, source in paths.items():
            content = contents[repo, ref, source]
            mode = trees[repo, ref][source]['mode']
            files[relative] = {'upstream_path': source, 'upstream_blob': git_hash(content), 'mode': mode}
            staged[name, relative] = content
        body = staged[name, 'SKILL.md'].decode('utf-8')
        if not re.search(rf'^name:\s*[\"\']?{re.escape(name)}[\"\']?\s*$', body, re.M):
            raise ValueError(f'unexpected skill identity: {name}')
        changes = []
        if name == 'vercel-react-best-practices':
            if not re.search(r'^license: MIT\s*$', body, re.M) or '  author: vercel' not in body:
                raise ValueError('upstream MIT declaration or attribution changed')
            mit = contents['emilkowalski/skills', '2d228630ba1446365f614a108cb8252f1feda202', 'LICENSE']
            terms = mit.decode().split('Permission is hereby granted', 1)[1]
            notice = 'MIT License\n\nUpstream author: Vercel (metadata.author: vercel).\nThe unchanged SKILL.md declares license: MIT. This source revision supplies\nno standalone license file; this local notice retains that declaration and\nincludes the standard MIT terms below without inventing an upstream copyright notice.\n\nPermission is hereby granted' + terms
            staged[name, 'LICENSE'] = notice.encode()
            files['LICENSE'] = {'upstream_path': None, 'upstream_blob': None, 'mode': '100644'}
            changes.append('LICENSE: local attribution and standard MIT terms from the explicit upstream SKILL.md declaration; no separate upstream license file exists')
        if name == 'review-animations':
            old = 'disable-model-invocation: true'
            if body.count(old) != 1:
                raise ValueError('review-animations override no longer matches upstream')
            body = body.replace(old, 'disable-model-invocation: false', 1)
            staged[name, 'SKILL.md'] = body.encode()
            changes.append('SKILL.md: set disable-model-invocation to false, preserving the review-only contract')
        metadata_path = 'agents/openai.yaml'
        metadata = staged.get((name, metadata_path), b'').decode('utf-8')
        if re.search(r'^policy:', metadata, re.M):
            if not re.search(r'^  allow_implicit_invocation: (?:true|false)\s*$', metadata, re.M):
                raise ValueError('nontrivial invocation metadata needs manual review')
            metadata = re.sub(r'^  allow_implicit_invocation: (?:true|false)\s*$', '  allow_implicit_invocation: true', metadata, flags=re.M)
        else:
            if not metadata:
                metadata = f'interface:\n  display_name: {json.dumps(name)}\n  short_description: {json.dumps("Apply the bundled " + name + " guidance to its matching task.")}\n'
            metadata = metadata.rstrip() + '\n\npolicy:\n  allow_implicit_invocation: true\n'
        staged[name, metadata_path] = metadata.encode()
        files.setdefault(metadata_path, {'upstream_path': None, 'upstream_blob': None, 'mode': '100644'})
        changes.append('agents/openai.yaml: allow matching project-local implicit invocation; preserve upstream interface fields')
        if 'SOURCE.md' in files:
            raise ValueError('SOURCE.md collision requires manual review')
        source_text = f'# Upstream source\n\n- Repository: https://github.com/{repo}\n- Commit: `{ref}`\n- Source directory: `{prefix}`\n- Selected on: 2026-10-20\n- License and applicable notices are included in this package.\n\n## Local changes\n\n' + '\n'.join(f'- {change}.' for change in changes) + '\n\nThe remaining upstream files are copied byte-for-byte. File identities are in\n[the package manifest](../manifest.json). Bundling does not install a runtime,\nexecute an installer, register subagents, or prove host-native selection.\n'
        staged[name, 'SOURCE.md'] = source_text.encode()
        files['SOURCE.md'] = {'upstream_path': None, 'upstream_blob': None, 'mode': '100644'}
        for relative, record in files.items():
            content = staged[name, relative]
            record['sha256'] = hashlib.sha256(content).hexdigest()
            record['installed_blob'] = git_hash(content)
        manifest['packages'][name] = {'source': repo, 'revision': ref, 'source_path': prefix, 'scope': 'design', 'implicit': True, 'customizations': changes, 'files': dict(sorted(files.items()))}
        print(f'{name}: {len(files)} files; {sum(len(staged[name, p]) for p in files)} bytes; {ref}')

    for name in ('agent-browser', 'typeui-fundamentals'):
        directory = DEST / name
        if not (directory / 'SKILL.md').is_file():
            raise ValueError(f'existing provider is missing: {name}')
        records = {}
        for path in sorted(directory.rglob('*')):
            if path.is_symlink():
                raise ValueError(f'existing provider contains symlink: {path}')
            if path.is_file():
                content = path.read_bytes()
                records[path.relative_to(directory).as_posix()] = {'sha256': hashlib.sha256(content).hexdigest(), 'installed_blob': git_hash(content), 'mode': '100755' if path.stat().st_mode & stat.S_IXUSR else '100644'}
        manifest['packages'][name] = {'source_record': 'SOURCE.md', 'scope': 'design', 'implicit': True, 'files': records}

    for (name, relative), content in staged.items():
        path = DEST / name / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        path.chmod(int(manifest['packages'][name]['files'][relative]['mode'], 8) & 0o777)
    (DEST / 'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    print(f'Imported {len(SOURCES)} packages; recorded {len(manifest["packages"])} total providers.')


if __name__ == '__main__':
    main()
