#!/usr/bin/env python3
"""Write the short story "Kantong Hujan" to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
The story is a complete short story in Bahasa Indonesia (715 characters),
written to be turned into AI animation: a ten-year-old sells rain in
plastic bags at the market during a drought.
"""
import os

STORY = (
    "Musim kemarau sudah delapan bulan ketika Kirana, sepuluh tahun, membuka "
    "lapak di pasar: hujan dijual dalam kantong plastik. \"Seribu rupiah, "
    "sekali siram,\" katanya. Orang-orang tertawa. Di dalam kantong-kantong "
    "itu, awan kecil berputar pelan, menunggu. Sore itu Bu Lastri datang "
    "dengan ember kosong dan mata lelah. Kebun cabainya sudah dua minggu tak "
    "disiram. Kirana mengambil kantong paling besar, memanjat pagar, dan "
    "menusuknya dengan jarum. Rintik kecil jatuh ke tanah retak. Tanah "
    "mengembang. Daun-daun layu perlahan tegak lagi. Bu Lastri menatap langit "
    "yang masih terik, lalu menatap Kirana. \"Besok bawa lagi,\" bisiknya. "
    "Kirana mengangguk. Malam itu, untuk pertama kalinya setelah delapan "
    "bulan, langit mendung."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space. Refuse to write anything else.
    if not 1 <= len(STORY) <= 1000 or not STORY.strip():
        raise SystemExit(f"story is {len(STORY)} characters, outside the 1-1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    # Verify the write round-trips exactly: what the grader reads must be
    # byte for byte the story above, or fail loudly instead of silently
    # submitting a truncated or re-encoded file.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != STORY:
        raise SystemExit("entry.txt round-trip mismatch: written text differs from STORY")
    print(f"wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
