"""Make the looping clip reel for the GHOST TRACK card on the Starrigan Games company page.

What it does: takes short pieces of the weekly reels' bare clips (the ones with
no labels drawn over them), crops each to the part of the console worth seeing
at a small size, fades each into the next, and writes one silent MP4 that loops
without a visible join.

How to run it (needs ffmpeg installed):

    python3 make_reel.py CLIPS_FOLDER OUTPUT.mp4

CLIPS_FOLDER holds the source clips named as in PIECES below. They come from the
weekly reel folders (output/weekly-reel/<date>/cut-N/clips/) in the GHOST TRACK
project's files.

To change the reel: edit PIECES. Each row is one piece, in play order.
"""

import subprocess
import sys
from pathlib import Path

# The picture size of the finished reel. 16:10, the same shape as the still
# picture it sits on top of (1280 x 800).
WIDTH, HEIGHT = 960, 600
FRAMES_PER_SECOND = 24
FADE_SECONDS = 0.8
# Picture quality: lower is sharper and heavier. 24 keeps the text readable
# at card size while the file stays small.
QUALITY = 24

# file name, start second, length in seconds, crop box "width:height:left:top"
# measured on the 1920 x 1080 source. Every crop box is 16:10.
PIECES = [
    # Nov 22 reel: a ship's camera watches its gun turn, then the alert goes red.
    ("1122-chase-camera.mp4", 4.5, 5.0, "760:475:1150:10"),
    # Dec 12 reel: reliving the battle, the camera flies in on a ship under Saturn.
    ("1212-relive.mp4", 0.3, 5.0, "1120:700:400:146"),
    # Nov 17 reel: the Debrief replays what you believed against what was true.
    ("1117-debrief.mp4", 1.0, 5.0, "1120:700:400:100"),
    # Nov 17 reel: the free camera closes on a hull.
    ("1117-free-camera.mp4", 2.8, 4.7, "1120:700:400:130"),
    # Dec 12 reel: Saturn on a camera feed, with the patchboard's cables below.
    ("1212-saturn-after.mp4", 3.0, 4.0, "720:450:1190:84"),
    # Dec 12 reel: Key Moments jumps from one moment of the battle to the next.
    ("1212-key-moments.mp4", 5.5, 5.0, "1120:700:400:60"),
]


def build_command(clips_folder: Path, output: Path) -> list[str]:
    """Return the ffmpeg command that renders the reel."""
    # The first piece is used twice: once at the start and once at the end, so
    # the last piece can fade back into it. Cutting the first fade's length off
    # the front then makes the end of the file match its start exactly.
    pieces = PIECES + [PIECES[0]]

    command = ["ffmpeg", "-y", "-loglevel", "error"]
    for name, start, length, _crop in pieces:
        command += ["-ss", str(start), "-t", str(length), "-i", str(clips_folder / name)]

    steps = []
    for index, (_name, _start, _length, crop) in enumerate(pieces):
        steps.append(
            f"[{index}:v]crop={crop},scale={WIDTH}:{HEIGHT}:flags=lanczos,"
            f"fps={FRAMES_PER_SECOND},setsar=1,format=yuv420p,setpts=PTS-STARTPTS[p{index}]"
        )

    # Chain the fades: each one starts FADE_SECONDS before the picture so far ends.
    so_far = "p0"
    length_so_far = pieces[0][2]
    for index in range(1, len(pieces)):
        fade_start = length_so_far - FADE_SECONDS
        steps.append(
            f"[{so_far}][p{index}]xfade=transition=fade:duration={FADE_SECONDS}:"
            f"offset={fade_start:.3f}[x{index}]"
        )
        so_far = f"x{index}"
        length_so_far = fade_start + pieces[index][2]

    loop_length = sum(piece[2] for piece in PIECES) - FADE_SECONDS * len(PIECES)
    steps.append(
        f"[{so_far}]trim=start={FADE_SECONDS}:duration={loop_length:.3f},setpts=PTS-STARTPTS[out]"
    )

    command += [
        "-filter_complex", ";".join(steps),
        "-map", "[out]",
        "-an",  # no sound
        "-c:v", "libx264", "-preset", "veryslow", "-crf", str(QUALITY),
        "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",  # lets the browser start playing before the whole file arrives
        str(output),
    ]
    return command


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    clips_folder, output = Path(sys.argv[1]), Path(sys.argv[2])
    missing = [name for name, *_ in PIECES if not (clips_folder / name).is_file()]
    if missing:
        sys.exit("Missing clips in " + str(clips_folder) + ": " + ", ".join(missing))
    subprocess.run(build_command(clips_folder, output), check=True)
    size_kb = output.stat().st_size / 1024
    print(f"Wrote {output} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
