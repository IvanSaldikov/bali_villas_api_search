import argparse
import json
import os

import requests


DEFAULT_BASE_URL = "https://bbq.estate"
DEFAULT_ENDPOINT = "/api/villas/search/"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Example script for requesting villas search API."
    )
    parser.add_argument(
        "--api-key",
        default=os.getenv("VILLA_API_KEY"),
        help="API key for Authorization: Bearer <api_key>. "
             "Can also be set via VILLA_API_KEY env var.",
    )
    parser.add_argument("--q", default=None, help="Text search query.")
    parser.add_argument("--area", default=None, help="District/area filter.")
    parser.add_argument("--currency", default="usd", help="Currency code, e.g. usd.")
    parser.add_argument("--price-min", type=int, default=None, help="Minimum price.")
    parser.add_argument("--price-max", type=int, default=None, help="Maximum price.")
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Request timeout in seconds (default: 30).",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if not args.api_key:
        parser.error("API key is required. Pass --api-key or set VILLA_API_KEY.")

    url = f"{DEFAULT_BASE_URL.rstrip('/')}{DEFAULT_ENDPOINT}"
    headers = {"Authorization": f"Bearer {args.api_key}"}
    params = {
        "q": args.q,
        "area": args.area,
        "currency": args.currency,
        "price_min": args.price_min,
        "price_max": args.price_max,
    }
    params = {key: value for key, value in params.items() if value is not None}

    try:
        response = requests.get(url, headers=headers, params=params, timeout=args.timeout)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        raise SystemExit(1)

    print(f"GET {response.url}")
    print(f"Status: {response.status_code}")

    try:
        payload = response.json()
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    except ValueError:
        print(response.text)

    if not response.ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
