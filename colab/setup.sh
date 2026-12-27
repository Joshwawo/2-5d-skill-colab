#!/usr/bin/env bash
set -euo pipefail

# Setup script for Google Colab (L4/T4 GPU)
# Registers NVIDIA libs for Blender, installs system fonts for 2D overlays,
# verifies Blender 5.2.6 SHA-256, and installs the pinned 2-5d-skill engine.

REPO_DIR="${REPO_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
SHORTS_HOME="${SHORTS_HOME:-/content/2-5d-skill-home}"
CACHE_DIR="${CACHE_DIR:-/content}"
BLENDER_VER="5.2.6"
BLENDER_SHA256="cb46b4a3f2cb033e4a1813d024ca5b184bd8738194e5aca8e6d313cd8a4cde4e"
BLENDER_TAR="blender-${BLENDER_VER}-linux-x64.tar.xz"
BLENDER_DIR="/content/blender-${BLENDER_VER}-linux-x64"

echo "=== 1/4 Registering NVIDIA libraries for Blender ==="
if [ -d /usr/lib64-nvidia ]; then
  echo "/usr/lib64-nvidia" > /etc/ld.so.conf.d/nvidia-colab.conf
  ldconfig
  export LD_LIBRARY_PATH="/usr/lib64-nvidia${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader || true

echo "=== 2/4 Installing system libs & 2D fonts ==="
apt-get update -qq
apt-get install -y -qq \
  ffmpeg fontconfig fonts-dejavu-core fonts-liberation \
  libegl1 libgl1 libgl1-mesa-dri libegl-mesa0 mesa-vulkan-drivers libgbm1 \
  libx11-6 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 \
  libxrandr2 libxinerama1 libxcursor1 libwayland-client0 libwayland-cursor0 \
  libwayland-egl1 libdecor-0-0 libsm6 libice6
fc-cache -f

echo "=== 3/4 Installing Blender ${BLENDER_VER} (SHA-256 verified) ==="
TAR_PATH="${CACHE_DIR}/${BLENDER_TAR}"
if [ ! -f "${TAR_PATH}" ]; then
  curl -fL --silent --show-error "https://download.blender.org/release/Blender5.2/${BLENDER_TAR}" -o "${TAR_PATH}"
fi
echo "${BLENDER_SHA256}  ${TAR_PATH}" | sha256sum -c -
if [ ! -x "${BLENDER_DIR}/blender" ]; then
  tar -xf "${TAR_PATH}" -C /content
fi

echo "=== 4/4 Setting up 2-5d-skill engine & venv ==="
unset DISPLAY || true
export BLENDER="${BLENDER_DIR}/blender"
export SHORTS_HOME="${SHORTS_HOME}"
VENV="${SHORTS_HOME}/venv"
PY="${VENV}/bin/python"
LOCK="${REPO_DIR}/scripts/requirements.lock"

if command -v uv >/dev/null 2>&1; then
  python3 "${REPO_DIR}/scripts/short.py" setup
  if [ ! -x "${PY}" ]; then
    uv venv --seed --python /usr/bin/python3 "${VENV}"
  fi
  uv pip install --python "${PY}" --require-hashes --only-binary=:all: -r "${LOCK}"
else
  python3 "${REPO_DIR}/scripts/short.py" setup --install
fi

"${PY}" "${REPO_DIR}/scripts/short.py" check
echo "READY: BLENDER=${BLENDER} SHORTS_HOME=${SHORTS_HOME}"
