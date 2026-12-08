#!/usr/bin/env bash
# Makes a Windows-safe copy of ChatCut's upload-media.mjs at $CC_UPLOAD.
# Bug: the helper passes a Windows temp path straight into ffmpeg's
# `ametadata=print:file=` filter option; the drive colon breaks the filter graph and the
# waveform step fails. Fix: forward slashes + escape the drive colon as "\\:".
set -euo pipefail
source "$(dirname "$0")/env.sh"
[ -n "$CC_UPLOAD_ORIG" ] && [ -f "$CC_UPLOAD_ORIG" ] || { echo "ChatCut plugin's upload-media.mjs not found under $PLUGINS/chatcut-inc — install the ChatCut plugin" >&2; exit 1; }
# Alternative without patching: cd into a scratch dir and pass --work-dir . so temp paths are bare file names.
mkdir -p "$(dirname "$CC_UPLOAD")"
node - "$CC_UPLOAD_ORIG" "$CC_UPLOAD" <<'EOF'
const fs = require("fs");
const [src, dst] = process.argv.slice(2);
let s = fs.readFileSync(src, "utf8");
// the plugin ships with CRLF line endings, so match any whitespace between the two lines
const anchor = /(ametadata=print:file=" \+\s*)metadataPath,/;
const fixed = 'metadataPath.split(String.fromCharCode(92)).join("/").replace(":", String.fromCharCode(92, 92) + ":"),';
if (s.includes(fixed)) { console.log("already patched"); }
else if (!anchor.test(s)) { console.error("patch anchor not found — plugin changed; inspect the ametadata line by hand"); process.exit(1); }
else { s = s.replace(anchor, (_, head) => head + fixed); console.log("patched"); }
fs.writeFileSync(dst, s);
console.log(dst);
EOF
