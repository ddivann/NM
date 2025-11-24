import subprocess
import sys

def run_lab(arg):
    p = subprocess.run([sys.executable, 'main.py', arg], capture_output=True, text=True)
    print('---', arg, '---')
    print('Return code:', p.returncode)
    print('Stdout:\n', p.stdout)
    print('Stderr:\n', p.stderr)

if __name__ == '__main__':
    run_lab('1')
    run_lab('2')
