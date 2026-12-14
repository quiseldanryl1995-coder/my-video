import subprocess

REPO = "https://github.com/quiseldanryl1995-coder/my-video.git"  # public repo
VERSION = "4.5.17"
NAME = f"blender-{VERSION}-linux-x64"

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

run("apt-get update && apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libsm6 libxkbcommon0")
run(f"wget -q https://download.blender.org/release/Blender4.5/{NAME}.tar.xz -P /tmp")
run(f"tar -xf /tmp/{NAME}.tar.xz -C /tmp")
run(f"git clone --depth 1 {REPO} /tmp/video")
run(f"/tmp/{NAME}/blender -b --python-exit-code 1 --python /tmp/video/blender/scene.py")
