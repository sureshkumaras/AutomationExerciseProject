"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

def run_tests(marker, report_name):
    return subprocess.run([
        sys.executable,
        "-m", "pytest",
        "-m", marker,
        "-n", "4",
        f"--html=reports/{report_name}",
        "--self-contained-html"
    ]).returncode


with ThreadPoolExecutor(max_workers=2) as executor:

    # TC1 runs separately
    tc1_future = executor.submit(run_tests, "tc1", "tc1_report.html")

    # Everything except TC1 and TC2 runs in parallel
    independent_future = executor.submit(
        run_tests,
        "not tc1 and not tc2",
        "independent_report.html"
    )

    # Wait only for TC1
    tc1_result = tc1_future.result()

    # TC2 runs only if TC1 succeeds
    if tc1_result == 0:
        print("TC1 PASSED - Starting TC2")
        tc2_result = run_tests("tc2", "tc2_report.html")
    else:
        print("TC1 FAILED - TC2 SKIPPED")
        tc2_result = 1

    # Wait for all independent tests
    independent_result = independent_future.result()


if tc1_result != 0 or tc2_result != 0 or independent_result != 0:
    sys.exit(1)

sys.exit(0)
"""