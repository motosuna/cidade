#!/usr/bin/env bash
# Prepares one GitHub machine: engine (pinned), our Portuguese changes, Blender 5.1 (bpy) and tools.
set -euo pipefail
ENGINE_SHA=709befbdfc002d8065014fffa1e86fe174f5b930
if [ "${2:-}" != "light" ]; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq --no-install-recommends ffmpeg libegl-mesa0 libgl1-mesa-dri libegl1 libgles2 \
    libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libgl1 >/dev/null
  pip install -q "bpy==5.1.*" numpy scipy pillow opencv-python-headless soundfile
fi
git init -q engine && cd engine
git remote add origin https://github.com/CocajolaOffical/town-story-engine.git
git fetch -q --depth 1 origin $ENGINE_SHA && git checkout -q FETCH_HEAD
cp -r ../overlay/. .
python - <<P
import json; s=json.load(open("settings.json")); s["blender"]="$GITHUB_WORKSPACE/ci/blender"; json.dump(s,open("settings.json","w"),indent=2)
P
mkdir -p bounce/clips && cp -r "../clips/$1" bounce/clips/
