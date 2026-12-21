#!/usr/bin/env python3
"""Build the served pages from the readable sources in _src/.

Usage: python3 _src/build.py

Each source file (index.html, index2.html) is split into <head>, body markup
and the trailing <script>. The output keeps <head> and the script, but the body
markup is shipped base64-encoded and injected by JavaScript, so the served HTML
contains no readable CV text for crawlers that don't execute JS.
(_src/ starts with "_", so GitHub Pages' Jekyll build does not publish it.)
"""
import base64, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
LOADER = """<noscript><p style="font:14px sans-serif;padding:2em;background:#fff">This page needs JavaScript enabled.</p></noscript>
<script>
/* Content is injected here; it is not present as plain text in the served HTML. */
(function () {
  var b = atob("%s"), u = new Uint8Array(b.length);
  for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
  document.body.insertAdjacentHTML("afterbegin", new TextDecoder("utf-8").decode(u));
})();
</script>
"""

for name in ("index.html", "index2.html"):
    src = (root / "_src" / name).read_text(encoding="utf-8")
    m = re.search(r"(?s)^(.*<body[^>]*>)\n?(.*?)(<script>.*)$", src)
    head, body, tail = m.groups()
    payload = base64.b64encode(body.encode("utf-8")).decode("ascii")
    (root / name).write_text(head + "\n" + LOADER % payload + tail, encoding="utf-8")
    print(name, "built,", len(payload), "bytes payload")
