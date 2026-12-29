import glob
import os

pairs = {")": "(", "]": "[", "}": "{"}

def balanced(line):
    stack = []
    for ch in line:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

os.makedirs("/output", exist_ok=True)
for path in sorted(glob.glob("/input/*.in")):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    out_path = os.path.join("/output", os.path.splitext(os.path.basename(path))[0] + ".out")
    with open(out_path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write("true\n" if balanced(line) else "false\n")
