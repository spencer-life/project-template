FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    clang-19 lld-19 build-essential python3 curl unzip libwayland-dev libxcb1-dev \
    libxcb-randr0-dev libxkbcommon-dev libfreetype-dev libharfbuzz-dev libfontconfig-dev \
    mesa-vulkan-drivers fonts-dejavu-core ripgrep fd-find jq gawk bat fzf hyperfine sd \
    && rm -rf /var/lib/apt/lists/*
ENV PATH="/usr/lib/llvm-19/bin:${PATH}"
