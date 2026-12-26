# /// script
# requires-python = ">=3.11"
# dependencies = ["substack-api-mcp==1.0.7"]
# ///
"""Upload a local image to your Substack and print its public URL.

Usage: uv run upload_image.py path/to/image.png [--check]
--check validates the file without uploading anything.
"""
import asyncio
import base64
import sys
from pathlib import Path

TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}


async def upload(path: Path) -> str:
    from substack_api_mcp import session
    from substack_api_mcp.core.context import ToolContext
    from substack_api_mcp.substack.client import call, publication

    ctx = ToolContext(session=session.load(), timeout_s=90)
    try:
        pub = await publication(ctx)
        data = base64.b64encode(path.read_bytes()).decode()
        image = f"data:{TYPES[path.suffix.lower()]};base64,{data}"
        result = await call(ctx, "POST", f"{pub['base']}/api/v1/image", body={"image": image})
        return result["url"]
    finally:
        await ctx.close()


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--check"]
    if len(args) != 1:
        sys.exit(__doc__)
    path = Path(args[0])
    if not path.is_file():
        sys.exit(f"File not found: {path}")
    if path.suffix.lower() not in TYPES:
        sys.exit(f"Unsupported image type: {path.suffix}. Use one of: {', '.join(TYPES)}")
    if "--check" in sys.argv:
        print(f"OK: {path.name}, {path.stat().st_size:,} bytes")
        return
    print(asyncio.run(upload(path)))


if __name__ == "__main__":
    main()
