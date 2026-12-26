"""让 Casks/pulsebar.rb 跟上 PulseBar 最新的正式版。

草稿和预发布不算。撤回了最新版（改成预发布），就退回上一个正式版；一个正式版都没有就保持现状。
文件不全、和 SHA256SUMS.txt 对不上，都报错停下，cask 不动。
"""
import hashlib, json, os, re, urllib.error, urllib.request
from pathlib import Path

API = "https://api.github.com/repos/eiaao/PulseBar"
DOWNLOADS = "https://github.com/eiaao/PulseBar/releases/download"
CASK = Path(__file__).parent.parent / "Casks/pulsebar.rb"


def get(url, headers={}):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as response:
            return response.read()
    except urllib.error.HTTPError as error:
        error.msg = f"{error.msg}: {url}"
        raise


def latest():
    """最新正式版的 tag；没有正式版返回 None。"""
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    try:
        return json.loads(get(f"{API}/releases/latest", headers))["tag_name"]
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
    get(API, headers)  # 仓库不在了也是 404，不能当成“没有正式版”
    return None


def main():
    tag = latest()
    if tag is None:
        return print("No official release yet; cask unchanged")
    if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise SystemExit(f"Unexpected tag: {tag}")
    version, cask = tag[1:], CASK.read_text()
    if f'version "{version}"' in cask:
        return print(f"Already at {version}")

    name = f"PulseBar-{version}-macos-universal.dmg"
    sums = get(f"{DOWNLOADS}/{tag}/SHA256SUMS.txt").decode()
    sha256 = hashlib.sha256(get(f"{DOWNLOADS}/{tag}/{name}")).hexdigest()
    if f"{sha256}  {name}" not in sums.splitlines():
        raise SystemExit(f"{name} does not match SHA256SUMS.txt")

    cask = re.sub(r'version ".*"', f'version "{version}"', cask, count=1)
    CASK.write_text(re.sub(r'sha256 ".*"', f'sha256 "{sha256}"', cask, count=1))
    print(f"Updated to {version}")


if __name__ == "__main__":
    main()
