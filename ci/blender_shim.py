"""Stand-in for the `blender` command on GitHub's machines: runs scripts with the bpy module (Blender 5.1)."""
import runpy
import sys

args = sys.argv[1:]
import bpy  # noqa: E402

if "--version" in args:
    print("Blender", bpy.app.version_string)
    sys.exit(0)
sys.argv = ["blender"] + args
i = 0
while i < len(args):
    a = args[i]
    if a in ("--python", "-P"):
        runpy.run_path(args[i + 1], run_name="__main__"); i += 2; continue
    if a == "--python-expr":
        exec(args[i + 1], {"__name__": "__main__"}); i += 2; continue
    if a == "--":
        break
    i += 1
