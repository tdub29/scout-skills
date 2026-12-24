---
name: throttle-test
description: "Throttle app CPU and Slow 3G; measure, test and fix interactions"
---

# Throttle test

Run the local browser performance workflow when the user requests `throttle-test`, throttled app testing or a mobile performance audit.

1. Resolve the owning project, local page and a CSS selector for common controls (tabs, navigation or other frequent actions). Read the project instructions for serving the app and authorized fixes. Confirm the project permits performance testing. Observe the existing deployment gates.
2. Use Python 3.10 or later with Playwright and its current Chromium build. On Ubuntu, make sure python3-venv is installed, then use a virtual environment. Run the following from the skill directory. Use a clean static build directory with public assets only, without secrets or symlinks. Set the page and selector for your project. Use only in-place controls that are safe to click repeatedly and remain in the same order. Navigation and replacement controls are unsupported.

   ```bash
   sudo apt install python3-venv
   python3 -m venv ~/.venvs/scout-perf
   source ~/.venvs/scout-perf/bin/activate
   python -m pip install -U playwright
   python -m playwright install chromium
   artifact="$(mktemp -d)"
   python scripts/interaction-perf.py --root /path/to/public --page index.html --selector 'button.tab' --widths 375,1280 --net 3g --shots "$artifact/before" --json "$artifact/before.json" > "$artifact/before.txt" && cat "$artifact/before.txt"
   ```

   On Windows, run the same Python commands in PowerShell with the virtual environment activated and a local artifact directory. Use the sandboxed browser. If system dependencies are missing, follow Playwright's current installation instructions. The runner uses 4x CPU throttling by default. Add `--rate 6` for a slower phone. Widths below 600 use mobile emulation and touch support. External requests are blocked. Report missing network-dependent views. Clicks are synthetic DOM clicks. Two animation frames approximate the next paint and exclude real input latency. Keep the terminal output for first paint and page load.

3. Inspect the saved screenshots at 375 and 1280 pixels, overflow, clipped controls and touch-target sizes (aim for 44 pixels). Identify interactions at or above 200 ms click-to-paint. Use the runner's first contentful paint, load and interaction timings as evidence.
4. When fixes are authorized, make focused changes in the project and rerun with the same arguments, substituting `after` for `before`. Keep evidence before and after each meaningful fix.
5. Write `SUMMARY.md` in the artifact directory with before/after median click-to-paint per control, first paint and page load on Slow 3G by width, and the changes made. Ship authorized fixes using the project's normal commit, PR and deployment procedure. Report the measured results and any limitations.
