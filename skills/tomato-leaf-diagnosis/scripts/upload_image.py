#!/usr/bin/env python3
"""Upload a local tomato leaf image to the Gradio host and print its file URL."""

import json
import mimetypes
import os
import sys
import urllib.request
import uuid

BASE_URL = "https://sudhir2016-mcp-test.hf.space"
UPLOAD_ENDPOINT = f"{BASE_URL}/gradio_api/upload"


def upload_file(file_path: str) -> str:
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"Image file not found: {file_path}")

    filename = os.path.basename(file_path)
    content_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    boundary = f"----AntigravityBoundary{uuid.uuid4().hex}"

    with open(file_path, "rb") as f:
        file_bytes = f.read()

    header = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="files"; filename="{filename}"\r\n'
        f"Content-Type: {content_type}\r\n\r\n"
    ).encode("utf-8")
    footer = f"\r\n--{boundary}--\r\n".encode("utf-8")
    body = header + file_bytes + footer

    req = urllib.request.Request(
        UPLOAD_ENDPOINT,
        data=body,
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Content-Length": str(len(body)),
        },
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=60) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    if not isinstance(payload, list) or not payload:
        raise RuntimeError(f"Unexpected upload response: {payload!r}")

    return f"{BASE_URL}/gradio_api/file={payload[0]}"


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <path-to-leaf-image>", file=sys.stderr)
        return 1

    try:
        url = upload_file(sys.argv[1])
    except Exception as exc:
        print(f"Upload failed: {exc}", file=sys.stderr)
        return 1

    print(url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
