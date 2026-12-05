
import asyncio
from pathlib import Path

import edge_tts
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("YouTube Voiceover Tool")


@mcp.tool()
async def generate_voiceover(
    text: str,
    voice: str = "en-US-GuyNeural"
) -> str:
    """Convert a script into an MP3 voiceover."""

    if not text.strip():
        return "Error: Please provide a script."

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "voiceover.mp3"

    communicate = edge_tts.Communicate(
        text,
        voice
    )

    await communicate.save(str(output_file))

    return f"Voiceover created: {output_file.resolve()}"


if __name__ == "__main__":
    mcp.run()
