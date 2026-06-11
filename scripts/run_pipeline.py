
"""
Master Pipeline Script
Runs all project scripts sequentially
"""

import subprocess
import sys

print("=" * 50)
print("BLUESTOCK MUTUAL FUND PIPELINE")
print("=" * 50)

scripts = [
    "scripts/data_ingestion.py",
    "scripts/live_nav_fetch.py",
    "scripts/compute_metrics.py"
]

for script in scripts:

    print(f"\nRunning: {script}")

    result = subprocess.run(
        [sys.executable, script]
    )

    if result.returncode != 0:

        print(
            f"Error while running {script}"
        )

        sys.exit(1)

    print(
        f"Completed: {script}"
    )


