"""Capture real screenshots of a RUNNING AERIS instance through Chrome DevTools (local Chrome, headless).

    .venv/bin/python scripts/capture_screenshots.py --url http://localhost:8600/?session=<id> --out docs/screenshots

Only captures what the app really renders; it clicks the five navigation tabs and saves one PNG per page.
Requires Google Chrome and the `websockets` package. Not part of the test suite.
"""

import argparse
import base64
import json
import subprocess
import time
import urllib.request
from pathlib import Path

from websockets.sync.client import connect

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAGES = [
    "Mission Control",
    "Mission State",
    "Decision Trace",
    "Mission History",
    "Research Lab",
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--port", type=int, default=9333)
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--height", type=int, default=1000)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", f"--remote-debugging-port={a.port}",
                             f"--window-size={a.width},{a.height}", "--user-data-dir=/tmp/aeris-shot-profile", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)  # fmt: skip
    try:
        for _ in range(40):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{a.port}/json"))
                break
            except OSError:
                time.sleep(0.5)
        ws_url = next(t["webSocketDebuggerUrl"] for t in tabs if t["type"] == "page")
        with connect(ws_url, max_size=None) as ws:
            n = 0

            def call(method: str, **params: object) -> dict:  # type: ignore[type-arg]
                nonlocal n
                n += 1
                ws.send(json.dumps({"id": n, "method": method, "params": params}))
                while True:
                    msg = json.loads(ws.recv())
                    if msg.get("id") == n:
                        return msg.get("result", {})

            call(
                "Emulation.setDeviceMetricsOverride",
                width=a.width,
                height=a.height,
                deviceScaleFactor=1,
                mobile=False,
            )
            call("Page.navigate", url=a.url)
            time.sleep(9)
            for i, page in enumerate(PAGES, 1):
                js = (
                    "(()=>{const l=[...document.querySelectorAll('label[data-testid=\"stRadioOption\"]')]"
                    ".find(x=>x.innerText.includes("
                    + json.dumps(page)
                    + "));if(l)l.click();return !!l;})()"
                )
                call("Runtime.evaluate", expression=js)
                time.sleep(5)
                shot = call("Page.captureScreenshot", format="png")
                path = a.out / f"aeris_{i}_{page.lower().replace(' & ', '_').replace(' ', '_')}.png"
                path.write_bytes(base64.b64decode(shot["data"]))
                print("saved", path)
    finally:
        proc.terminate()


if __name__ == "__main__":
    main()
