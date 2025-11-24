import os
import sys

errors = 0
for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.py'):
            p = os.path.join(root, f)
            try:
                with open(p, 'r', encoding='utf-8') as fh:
                    source = fh.read()
                compile(source, p, 'exec')
            except Exception as e:
                print(f"ERROR in {p}: {type(e).__name__}: {e}")
                errors += 1

if errors:
    print(f"Found {errors} syntax error(s)")
    sys.exit(1)
else:
    print("No syntax errors found.")
