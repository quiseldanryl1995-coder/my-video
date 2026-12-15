import subprocess
import os

# Local Blender path — set this to your Blender installation directory
# Common locations:
#   Windows: r"C:\Program Files\Blender Foundation\Blender"
#   Windows (Portable): r"D:\blender\blender.exe"
#   Linux: "/usr/local/blender/blender"
#   Mac: "/Applications/Blender.app/Contents/MacOS/blender"
BLENDER_PATH = r"C:\Program Files\Blender Foundation\Blender"  # <- CHANGE THIS

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

# Use local Blender if path is set and exists
if BLENDER_PATH and os.path.exists(BLENDER_PATH):
    blender_exe = os.path.join(BLENDER_PATH, "blender.exe") if os.name == "nt" else os.path.join(BLENDER_PATH, "blender")
    if os.path.exists(blender_exe):
        run(f'"{blender_exe}" -b --python-exit-code 1 --python /tmp/video/blender/scene.py')
    else:
        print(f"⚠️ Blender executable not found at: {blender_exe}")
        print("   Set BLENDER_PATH in render.py to your Blender installation directory")
        # Fall back to downloading
        REPO = "https://github.com/quiseldanryl1995-coder/my-video.git"
        VERSION = "4.5.17"
        NAME = f"blender-{VERSION}-linux-x64"
        run("apt-get update && apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libsm6 libxkbcommon0")
        run(f"wget -q https://download.blender.org/release/Blender4.5/{NAME}.tar.xz -P /tmp")
        run(f"tar -xf /tmp/{NAME}.tar.xz -C /tmp")
        run(f"git clone --depth 1 {REPO} /tmp/video")
        run(f"/tmp/{NAME}/blender -b --python-exit-code 1 --python /tmp/video/blender/scene.py")
else:
    REPO = "https://github.com/quiseldanryl1995-coder/my-video.git"
    VERSION = "4.5.17"
    NAME = f"blender-{VERSION}-linux-x64"
    run("apt-get update && apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libsm6 libxkbcommon0")
    run(f"wget -q https://download.blender.org/release/Blender4.5/{NAME}.tar.xz -P /tmp")
    run(f"tar -xf /tmp/{NAME}.tar.xz -C /tmp")
    run(f"git clone --depth 1 {REPO} /tmp/video")
    run(f"/tmp/{NAME}/blender -b --python-exit-code 1 --python /tmp/video/blender/scene.py")
