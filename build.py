"""Build the offline handout with Pandoc 3."""

from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parent
HANDOUT = ROOT / "handout"
PAGES = [
    "00-start.md",
    *(f"micro-{chapter:02}.md" for chapter in range(1, 8)),
    "mcu-01-basics.md",
    "mcu-02-drawings.md",
    "mcu-03-drills.md",
]


def main():
    subprocess.run(
        [
            "pandoc",
            "--from=markdown+markdown_in_html_blocks",
            "--to=html5",
            "--standalone",
            "--embed-resources",
            "--no-highlight",
            "--template=../template.html",
            "--css=../style.css",
            "--output=../index.html",
            *PAGES,
        ],
        cwd=HANDOUT,
        check=True,
    )


if __name__ == "__main__":
    main()
