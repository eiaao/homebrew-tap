"""用本机的假 Release 测 update.py：python3 .github/test_update.py"""
import hashlib, http.server, json, re, tempfile, threading, unittest, urllib.error
from pathlib import Path

import update

DMG = b"disk image"
NAME = "PulseBar-1.2.3-macos-universal.dmg"
SUMS = f"{hashlib.sha256(DMG).hexdigest()}  {NAME}\n".encode()
LATEST = json.dumps({"tag_name": "v1.2.3"}).encode()
# 起点版本写死：真实的 cask 哪天正好是 1.2.3，测试也照样能过。
ORIGINAL = re.sub(r'version ".*"', 'version "1.0.0"', update.CASK.read_text(), count=1)


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = self.server.files.get(self.path)
        self.send_response(404 if body is None else 200)
        self.end_headers()
        self.wfile.write(body or b"")

    def log_message(self, *args): pass


class UpdateTest(unittest.TestCase):
    def setUp(self):
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        base = f"http://127.0.0.1:{self.server.server_port}"
        update.API, update.DOWNLOADS, update.CASK = f"{base}/repo", f"{base}/dl", Path(folder.name) / "pulsebar.rb"
        update.CASK.write_text(ORIGINAL)
        self.server.files = {"/repo": b"{}", "/repo/releases/latest": LATEST,
                             "/dl/v1.2.3/SHA256SUMS.txt": SUMS, f"/dl/v1.2.3/{NAME}": DMG}

    def fails(self, error):
        with self.assertRaises(error):
            update.main()
        self.assertEqual(update.CASK.read_text(), ORIGINAL)

    def test_new_version_then_same_version(self):
        update.main()
        updated = update.CASK.read_text()
        changed = [new.strip() for old, new in zip(ORIGINAL.splitlines(), updated.splitlines()) if old != new]
        self.assertEqual(changed, ['version "1.2.3"', f'sha256 "{hashlib.sha256(DMG).hexdigest()}"'])
        self.server.files = {"/repo/releases/latest": LATEST}  # 同版本不再下载
        update.main()
        self.assertEqual(update.CASK.read_text(), updated)

    def test_no_official_release(self):
        """只有预发布时，GitHub 的 releases/latest 同样是 404。"""
        del self.server.files["/repo/releases/latest"]
        update.main()
        self.assertEqual(update.CASK.read_text(), ORIGINAL)

    def test_repository_gone(self):
        self.server.files = {}
        self.fails(urllib.error.HTTPError)

    def test_missing_files(self):
        for path in ("/dl/v1.2.3/SHA256SUMS.txt", f"/dl/v1.2.3/{NAME}"):
            with self.subTest(path):
                body = self.server.files.pop(path)
                self.fails(urllib.error.HTTPError)
                self.server.files[path] = body

    def test_wrong_checksum(self):
        self.server.files[f"/dl/v1.2.3/{NAME}"] = b"truncated"
        self.fails(SystemExit)


if __name__ == "__main__":
    unittest.main()
