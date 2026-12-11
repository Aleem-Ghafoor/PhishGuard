import time
import math
import statistics
from datetime import datetime
from pathlib import Path

import requests

BASE_URL = "http://127.0.0.1:8000"
SCAN_PAGE = f"{BASE_URL}/scanner/scan/"
SCAN_API = f"{BASE_URL}/scanner/scan_api/"

TEST_URL = "https://example.com"
TOTAL_REQUESTS = 50
BATCH_SIZE = 10
WAIT_SECONDS = 61

session = requests.Session()
response_times = []
success = 0
failures = 0

print("Fetching CSRF token...")

page = session.get(SCAN_PAGE, timeout=10)
page.raise_for_status()

csrf_token = session.cookies.get("csrftoken")

if not csrf_token:
    raise RuntimeError("CSRF token not found. Check the scan page.")

print("CSRF token obtained.")
print("Starting NFR-01 performance benchmark...\n")

for i in range(TOTAL_REQUESTS):

    batch_number = i // BATCH_SIZE + 1

    start = time.perf_counter()

    try:
        response = session.post(
            SCAN_API,
            data={"url": TEST_URL},
            headers={"X-CSRFToken": csrf_token},
            timeout=15
        )

        elapsed = time.perf_counter() - start
        response_times.append(elapsed)

        if response.status_code == 200:
            success += 1
            print(f"Request {i+1}: SUCCESS - {elapsed:.3f}s")

        elif response.status_code == 429:
            failures += 1
            print("Rate limit reached. Stopping benchmark.")
            break

        else:
            failures += 1
            print(
                f"Request {i+1}: HTTP {response.status_code}"
                f" - {elapsed:.3f}s"
            )

    except requests.RequestException as error:
        failures += 1
        print(f"Request {i+1}: FAILED - {error}")

    # Wait between batches to let the rate-limit window expire.
    if i + 1 < TOTAL_REQUESTS and (i + 1) % BATCH_SIZE == 0:
        print(f"\nBatch {batch_number} completed.")
        print(f"Waiting {WAIT_SECONDS} seconds...\n")
        time.sleep(WAIT_SECONDS)

if not response_times:
    raise RuntimeError("No response times were recorded.")

sorted_times = sorted(response_times)
p95_index = math.ceil(0.95 * len(sorted_times)) - 1

average = statistics.mean(response_times)
minimum = min(response_times)
maximum = max(response_times)
p95 = sorted_times[p95_index]

results = [
    "NFR-01 PERFORMANCE BENCHMARK",
    f"Date: {datetime.now().isoformat(timespec='seconds')}",
    f"Endpoint: {SCAN_API}",
    f"Test URL: {TEST_URL}",
    f"Planned requests: {TOTAL_REQUESTS}",
    f"Successful requests: {success}",
    f"Failed requests: {failures}",
    f"Measured responses: {len(response_times)}",
    f"Average response time: {average:.3f} seconds",
    f"Minimum response time: {minimum:.3f} seconds",
    f"Maximum response time: {maximum:.3f} seconds",
    f"P95 response time: {p95:.3f} seconds",
    f"Responses within 3 seconds: {sum(t <= 3 for t in response_times)}",
]

report = "\n".join(results)

print("\n" + report)

output_dir = Path("docs/quality/test-evidence")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "NFR-01-performance-benchmark.txt"
output_file.write_text(report + "\n", encoding="utf-8")

print(f"\nEvidence saved to: {output_file}")

