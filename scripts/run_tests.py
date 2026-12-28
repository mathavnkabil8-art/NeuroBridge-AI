"""
NeuroBridge AI — Automated Test Runner Script
Executes the test suite and outputs diagnostic metrics for quality assurance.
"""

import sys
import subprocess


def main():
    print("=" * 70)
    print("NeuroBridge AI — Automated Quality Assurance Test Suite")
    print("=" * 70)

    cmd = [sys.executable, "-m", "pytest", "tests", "-v", "--tb=short"]
    result = subprocess.run(cmd)

    if result.returncode == 0:
        print("\n[SUCCESS] All unit tests passed successfully!")
    else:
        print(f"\n[FAILURE] Test suite returned exit code {result.returncode}")

    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
