"""Splits a clip into pieces of frames, one GitHub machine per piece. Prints the matrix as JSON."""
import importlib.util
import json
import math
import os
import sys

clip = sys.argv[1]
MACHINES = int(sys.argv[2]) if len(sys.argv) > 2 else 18
spec = importlib.util.spec_from_file_location("story", os.path.join(clip, "story.py"))
story = importlib.util.module_from_spec(spec)
spec.loader.exec_module(story)
lens = [b - a for a, b in (story.frames_of(t0, t1) for _, t0, t1, *_ in story.SEGMENTS)]
size = max(10, math.ceil(sum(lens) / MACHINES))
out = []
for seg, n in enumerate(lens):
    k = max(1, math.ceil(n / size))
    step = math.ceil(n / k)
    for a in range(1, n + 1, step):
        out.append({"seg": seg, "frames": "%d-%d" % (a, min(n, a + step - 1))})
print(json.dumps(out))
