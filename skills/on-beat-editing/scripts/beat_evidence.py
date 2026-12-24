"""Find audio attack candidates and audit observed edit frames on an exported clock."""
import argparse
import json
import math
import subprocess
from fractions import Fraction
from pathlib import Path


def probe(path, *args):
    return json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", *args, "-of", "json", str(path)]
    ))


def candidate_attacks(args):
    import numpy as np
    from scipy import ndimage, signal

    sample_rate = 48000
    measure_rate = 500
    hop = sample_rate // measure_rate
    low, high = args.band
    if not 0 < low < high < sample_rate / 2:
        raise ValueError("The band must lie inside the decoded audio frequency range")
    if args.start < 0 or args.length <= 0 or args.gap <= 0:
        raise ValueError("Use a nonnegative start and positive length and minimum gap")
    if not 0 < args.prominence <= 1:
        raise ValueError("Prominence is a fraction in (0, 1]")

    data = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", str(args.start), "-i", str(args.media),
        "-t", str(args.length), "-map", "0:a:0", "-ac", "1", "-ar", str(sample_rate),
        # Preserve delayed audio and timestamp gaps in the program clock.
        "-af", f"aresample={sample_rate}:async=1:first_pts=0:min_hard_comp=0.005",
        "-f", "f32le", "-",
    ])
    samples = np.frombuffer(data, dtype="<f4")
    count = len(samples) // hop
    if count < measure_rate // 5:
        raise ValueError("Less than 0.2 seconds of audio decoded")
    filt = signal.butter(3, (low, high), fs=sample_rate, btype="bandpass", output="sos")
    band = signal.sosfilt(filt, samples[:count * hop])
    rms = np.sqrt((band.reshape(count, hop) ** 2).mean(axis=1))
    envelope = ndimage.gaussian_filter1d(rms, 2)
    if envelope.max() == 0:
        return []
    slope = np.gradient(envelope)
    peaks, _ = signal.find_peaks(
        envelope, prominence=args.prominence * envelope.max(),
        distance=max(1, round(args.gap * measure_rate)),
    )
    rows = []
    for peak in peaks:
        first = max(0, peak - round(.13 * measure_rate))
        rise = first + int(np.argmax(slope[first:peak + 1]))
        leading = rise
        threshold = .36 * slope[rise]
        while leading > first and slope[leading - 1] >= threshold:
            leading -= 1
        rows.append({
            "attack_seconds": round(args.start + leading / measure_rate, 6),
            "peak_seconds": round(args.start + int(peak) / measure_rate, 6),
            "peak_rms": round(float(envelope[peak]), 6),
            "rise_per_second": round(float(slope[rise]) * measure_rate, 6),
        })
    return rows


def displayed_clock(media):
    result = probe(
        media, "-select_streams", "v:0", "-show_frames", "-show_format",
        "-show_entries", "frame=best_effort_timestamp_time:format=start_time",
    )
    start = Fraction(result["format"].get("start_time", "0"))
    clock = [Fraction(f["best_effort_timestamp_time"]) - start for f in result["frames"]]
    if len(clock) < 2 or any(b <= a for a, b in zip(clock, clock[1:])):
        raise ValueError("No strictly increasing displayed video clock")
    return clock


def audit(args):
    clock = displayed_clock(args.media)
    cues = json.loads(args.cues.read_text(encoding="utf-8-sig"))
    if not isinstance(cues, list) or not cues:
        raise ValueError("Cues must be a nonempty JSON list")
    results = []
    for cue in cues:
        frame = cue["frame"]
        if type(frame) is not int or not 0 <= frame < len(clock):
            raise ValueError(f"Observed frame is outside the displayed clock: {frame}")
        auditory = Fraction(str(cue["audio_seconds"]))
        expected = auditory + Fraction(str(cue.get("offset_seconds", 0)))
        difference = clock[frame] - expected
        side = frame - 1 if difference > 0 else frame + 1
        if not 0 <= side < len(clock):
            side = frame + 1 if side < 0 else frame - 1
        tolerance = abs(clock[frame] - clock[side]) / 2
        if args.tolerance_ms is not None:
            tolerance = Fraction(str(args.tolerance_ms)) / 1000
        results.append({
            "label": cue["label"], "frame": frame,
            "display_seconds": round(float(clock[frame]), 6),
            "audio_seconds": float(auditory),
            "error_ms": round(float(difference) * 1000, 3),
            "within_tolerance": abs(difference) <= tolerance + Fraction(1, 1000000),
        })
    return results


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="operation", required=True)
    scan = sub.add_parser("scan", help="Report envelope attack candidates")
    scan.add_argument("media", type=Path)
    scan.add_argument("--start", type=float, default=0)
    scan.add_argument("--length", type=float, default=8)
    scan.add_argument("--band", type=float, nargs=2, default=(44, 150))
    scan.add_argument("--gap", type=float, default=.22, help="Minimum candidate separation in seconds")
    scan.add_argument("--prominence", type=float, default=.15, help="Fraction of peak envelope level")
    check = sub.add_parser("audit", help="Check observed frames against selected audio cues")
    check.add_argument("media", type=Path)
    check.add_argument("cues", type=Path)
    check.add_argument("--tolerance-ms", type=float)
    args = cli.parse_args()
    if args.operation == "scan":
        distances = (args.start, args.length, args.gap, args.prominence, *args.band)
        if not all(math.isfinite(x) for x in distances):
            cli.error("Audio scan parameters must be finite")
        print(json.dumps(candidate_attacks(args), indent=2))
        return 0
    if args.tolerance_ms is not None and (not math.isfinite(args.tolerance_ms) or args.tolerance_ms < 0):
        cli.error("Tolerance must be finite and nonnegative")
    results = audit(args)
    print(json.dumps(results, indent=2))
    return int(any(not row["within_tolerance"] for row in results))


if __name__ == "__main__":
    raise SystemExit(main())
