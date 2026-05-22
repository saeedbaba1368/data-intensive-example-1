"""
Demonstrates the difference between data-intensive and compute-intensive operations.
Kleppmann: Data-intensive means limited by data size, not CPU.
"""

import time
import random

def compute_intensive(n):
    """CPU is the limit - mathematical calculation"""
    result = 0
    for i in range(n):
        result += i * i * i
    return result

def data_intensive(n):
    """Data/IO is the limit - moving and storing data"""
    data = [random.randint(1, 1000) for _ in range(n)]
    # Writing to disk
    with open('large_file.txt', 'w') as f:
        for item in data:
            f.write(f"{item}\n")
    # Reading back
    with open('large_file.txt', 'r') as f:
        lines = f.readlines()
    return len(lines)

if __name__ == "__main__":
    print("Compute-intensive (CPU limit):")
    start = time.time()
    compute_intensive(10_000_000)
    print(f"  Time: {time.time() - start:.2f}s")
    
    print("\nData-intensive (Data/IO limit):")
    start = time.time()
    data_intensive(500_000)
    print(f"  Time: {time.time() - start:.2f}s")
    print("  Bottleneck: Disk I/O, not CPU")