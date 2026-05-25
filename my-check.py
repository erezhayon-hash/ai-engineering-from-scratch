#!/usr/bin/env python3
import subprocess
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

checks = {
    'Python': ['python', '--version'],
    'Git': ['git', '--version'],
    'Node.js': ['node', '--version'],
    'Rust': ['rustc', '--version'],
}

print("=== My Personal Environment Check ===")
for name, cmd in checks.items():
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(f"✅ {name}: {result.stdout.strip()}")
    except:
        print(f"❌ {name}: NOT FOUND")

# Python libraries
try:
    import numpy as np
    print(f"✅ NumPy: {np.__version__}")
except:
    print("❌ NumPy: NOT FOUND")

try:
    import torch
    print(f"✅ PyTorch: {torch.__version__}")
except:
    print("❌ PyTorch: NOT FOUND")

print("=== Check Complete ===")
