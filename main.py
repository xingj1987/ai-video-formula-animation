"""Best AI Video Formula for Animation - make.fun bounty entry.

Writes the entry formula to /output/entry.txt (the grader sets
MAKEFUN_OUTPUT_DIR). Deterministic, standard library only.
Gate: UTF-8 text of 1-1000 characters (Unicode code points).
"""

import os

SECTIONS = [
    (
        "Character Lock",
        "sheet(front/side)+ref+anchor verbatim/prompt; fixed seed; "
        "vary action. Negative: no face/outfit/species change.",
    ),
    (
        "Sound Design",
        "one voice ID/character, never re-voiced; bed rain "
        "-18dB+piano 72bpm; SFX rain/chime/meow; voice -12LUFS, "
        "duck -6dB.",
    ),
    (
        "Visual Quality",
        "9:16 1080x1920 24fps Pixar-style 3D warm light; smooth "
        "slow push/pan only; one LUT all scenes.",
    ),
    (
        "Prompt Formula",
        "[ANCHOR name+traits+outfit+seed+ref]+[action]+[camera]+"
        "[style]+[voice+bed+SFX]+[negative]. Flow: "
        "sheet>still>image-to-video>voice/SFX>edit. Tools: "
        "image+video models, TTS, editor.",
    ),
    (
        "Example Application",
        "Milo, small orange tabby, big green eyes, blue knitted "
        "scarf, seed4217, milo_ref.png. S1 alone, gentle rain, "
        "unlit lantern, push-in. S2 lantern warm gold, rain "
        "sparkles, pan. S3 shares light with friends under one "
        "big umbrella, wide. Audio: rain+piano+milo_v1.",
    ),
    (
        "Limitations & Quality Control",
        "QC vs ref; reject limb/outfit/voice drift; redo failed "
        "scene, same seed/ref. One action/clip; paws/crowds "
        "drift first.",
    ),
]

REQUIRED_SECTIONS = [name for name, _body in SECTIONS]
MIN_CHARS = 1
MAX_CHARS = 1000


def build_text():
    return "\n".join(f"{name}: {body}" for name, body in SECTIONS)


def check_text(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside "
            f"{MIN_CHARS}-{MAX_CHARS} chars"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    positions = []
    for name in REQUIRED_SECTIONS:
        marker = f"{name}:"
        if marker not in text:
            raise ValueError(f"missing required section: {name}")
        positions.append(text.index(marker))
    if positions != sorted(positions):
        raise ValueError("required sections out of order")
    for token in ("seed4217", "milo_ref.png", "milo_v1", "S1", "S2", "S3"):
        if token not in text:
            raise ValueError(f"missing scene/anchor token: {token}")
    text.encode("utf-8")


def main():
    text = build_text()
    check_text(text)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, f".entry.txt.{os.getpid()}.tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, final_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
