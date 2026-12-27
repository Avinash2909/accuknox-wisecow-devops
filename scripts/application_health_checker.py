
import requests
import time
import argparse
from datetime import datetime


def check_application(url, timeout):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        response = requests.get(url, timeout=timeout)

        if 200 <= response.status_code < 300:
            print(
                f"[{current_time}] UP - {url} "
                f"(HTTP {response.status_code})"
            )
        else:
            print(
                f"[{current_time}] DOWN - {url} "
                f"(HTTP {response.status_code})"
            )

    except requests.exceptions.Timeout:
        print(f"[{current_time}] DOWN - {url} (Request timed out)")

    except requests.exceptions.RequestException as error:
        print(f"[{current_time}] DOWN - {url} ({error})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Application Health Checker"
    )

    parser.add_argument(
        "--url",
        required=True,
        help="Application URL to monitor"
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=10,
        help="Time between health checks in seconds"
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=5,
        help="HTTP request timeout in seconds"
    )

    args = parser.parse_args()

    print("=" * 55)
    print("          APPLICATION HEALTH CHECKER")
    print("=" * 55)
    print(f"Monitoring URL: {args.url}")
    print(f"Check interval: {args.interval} seconds")
    print("Press Ctrl+C to stop monitoring.\n")

    try:
        while True:
            check_application(args.url, args.timeout)
            time.sleep(args.interval)

    except KeyboardInterrupt:
        print("\nApplication health monitoring stopped.")
