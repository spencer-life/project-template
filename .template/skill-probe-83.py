"""Temporary isolated native-discovery probe; no login, thread, or model turn."""
import hashlib
import json
import os
from pathlib import Path
import selectors
import shutil
import subprocess
import tarfile
import tempfile
import time
import urllib.request

root = Path.cwd()
out = Path(os.environ['RUNNER_TEMP']) / 'skill-probe-83'
out.mkdir()


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'project-template-discovery-83'})
    with urllib.request.urlopen(request, timeout=90) as response:
        return response.read()


release = json.loads(fetch('https://api.github.com/repos/openai/codex/releases/tags/rust-v0.163.0'))
asset = next(a for a in release['assets'] if a['name'] == 'codex-x86_64-unknown-linux-musl.tar.gz')
download = fetch(asset['browser_download_url'])
digest = 'sha256:' + hashlib.sha256(download).hexdigest()
if digest != asset.get('digest'):
    raise SystemExit('official release digest mismatch')
archive = out / 'codex.tar.gz'
archive.write_bytes(download)
with tarfile.open(archive) as tar:
    member = next(m for m in tar.getmembers() if m.isfile() and Path(m.name).name == 'codex-x86_64-unknown-linux-musl')
    stream = tar.extractfile(member)
    if stream is None:
        raise SystemExit('missing Codex executable')
    binary = out / 'codex'
    binary.write_bytes(stream.read())
    binary.chmod(0o755)
archive.unlink()
for tool in ('ruff', 'rumdl', 'taplo', 'mise'):
    path = shutil.which(tool)
    if not path:
        raise SystemExit('missing pinned tool: ' + tool)
    shutil.copy2(Path(path).resolve(), out / tool)
report = {'revision': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(), 'asset': asset['name'], 'digest': digest}
with tempfile.TemporaryDirectory() as directory:
    home = Path(directory)
    codex_home = home / 'codex-home'
    codex_home.mkdir()
    env = {'HOME': str(home), 'CODEX_HOME': str(codex_home), 'PATH': os.environ['PATH'], 'LANG': 'C.UTF-8'}
    for command in (['--version'], ['debug', '--help']):
        result = subprocess.run([str(binary), *command], env=env, cwd=root, text=True, capture_output=True, timeout=20)
        report[' '.join(command)] = {'exit': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr}
    with (out / 'server.stderr').open('w') as errors:
        proc = subprocess.Popen([str(binary), 'app-server'], cwd=root, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors, text=True, bufsize=1)
        try:
            def send(value):
                proc.stdin.write(json.dumps(value) + '\n')
                proc.stdin.flush()
            def receive(identifier):
                poll = selectors.DefaultSelector()
                poll.register(proc.stdout, selectors.EVENT_READ)
                deadline = time.monotonic() + 45
                try:
                    while time.monotonic() < deadline:
                        if not poll.select(1):
                            continue
                        line = proc.stdout.readline()
                        if not line:
                            raise RuntimeError('app-server closed stdout')
                        message = json.loads(line)
                        if message.get('id') == identifier:
                            return message
                    raise TimeoutError('app-server response deadline')
                finally:
                    poll.close()
            send({'method': 'initialize', 'id': 0, 'params': {'clientInfo': {'name': 'template_skill_probe', 'version': '1.0.0'}}})
            report['initialize'] = receive(0)
            send({'method': 'initialized', 'params': {}})
            send({'method': 'skills/list', 'id': 1, 'params': {'cwds': [str(root), str(root / 'docs')], 'forceReload': True}})
            report['skills/list'] = receive(1)
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
(out / 'discovery.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
