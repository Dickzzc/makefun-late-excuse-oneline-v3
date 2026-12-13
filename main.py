import os

SENTENCE = "Sorry I'm late: my houseplant filed a noise complaint against my alarm clock, and I had to mediate before either would let me leave."

# Gate: write the single UTF-8 line (1-200 chars) to entry.txt in the output dir.
assert 1 <= len(SENTENCE) <= 200
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(output_dir, exist_ok=True)
path = output_dir + "/entry.txt"
f = open(path, "w", encoding="utf-8")
f.write(SENTENCE)
f.close()
os.chmod(path, 0o644)
