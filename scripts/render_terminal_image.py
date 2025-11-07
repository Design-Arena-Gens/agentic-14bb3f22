import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def render_terminal_image(source_path: Path, target_path: Path) -> None:
    text = source_path.read_text()
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    font_size = 28
    font = ImageFont.truetype(font_path, font_size)

    lines = text.rstrip("\n").split("\n")
    if not lines:
        lines = [""]

    max_width = max(font.getlength(line) for line in lines)
    line_height = font_size + 10
    padding = 40

    img_width = int(math.ceil(max_width + padding * 2))
    img_height = int(math.ceil(len(lines) * line_height + padding * 2))

    image = Image.new("RGB", (img_width, img_height), "#1b1b1f")
    draw = ImageDraw.Draw(image)

    y = padding
    for line in lines:
        draw.text((padding, y), line, font=font, fill="#e8e8e8")
        y += line_height

    target_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(target_path)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: render_terminal_image.py <input_text> <output_image>")

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    render_terminal_image(src, dst)


if __name__ == "__main__":
    main()
