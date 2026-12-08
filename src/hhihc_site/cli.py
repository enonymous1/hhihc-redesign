"""hhihc-site serve | freeze.

serve uses the next-available-port rule: the configured port is a
preference, probe upward up to 10 attempts, log the actual URL.
"""

from __future__ import annotations

import argparse
import socket
import sys
from pathlib import Path

from .app import create_app


def find_available_port(preferred: int, attempts: int = 10) -> int:
    for offset in range(attempts):
        port = preferred + offset
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            try:
                sock.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    raise SystemExit(f"No free port in {preferred}-{preferred + attempts - 1}")


def freeze(destination: str | None = None) -> Path:
    try:
        from flask_frozen import Freezer
    except ImportError:
        raise SystemExit(
            "Frozen-Flask is not installed. Install dev extras: pip install -e .[dev]"
        ) from None
    app = create_app()
    if destination:
        app.config["FREEZER_DESTINATION"] = str(Path(destination).resolve())
    freezer = Freezer(app)

    @freezer.register_generator
    def redirect_urls():
        from .data import REDIRECTS

        yield from REDIRECTS

    freezer.freeze()
    return Path(app.config["FREEZER_DESTINATION"])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="hhihc-site")
    sub = parser.add_subparsers(dest="command", required=True)
    serve = sub.add_parser("serve", help="Run the demo locally")
    serve.add_argument("--port", type=int, default=5000)
    frz = sub.add_parser("freeze", help="Freeze to static HTML for GitHub Pages")
    frz.add_argument("--destination", default=None)
    args = parser.parse_args(argv)

    if args.command == "serve":
        port = find_available_port(args.port)
        if port != args.port:
            print(f"Port {args.port} is taken; serving on {port} instead.")
        print(f"Serving redesign demo at http://127.0.0.1:{port}/")
        create_app().run(host="127.0.0.1", port=port)
        return 0
    out = freeze(args.destination)
    print(f"Frozen demo written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
