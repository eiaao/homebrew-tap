cask "pulsebar" do
  version "0.3.3"
  sha256 "06b2ce5b6fb124a65135cc9f26b392033453081b9f7ad3a7ae0d2cb662cbcc86"

  url "https://github.com/eiaao/PulseBar/releases/download/v#{version}/PulseBar-#{version}-macos-universal.dmg"
  name "PulseBar"
  desc "Menu bar monitor for AI subscription quotas and token usage"
  homepage "https://pulsebar.top/"

  livecheck do
    url :url
    strategy :github_latest
  end

  auto_updates true
  depends_on macos: :sequoia

  app "PulseBar.app"

  uninstall quit: "top.pulsebar.app"

  zap trash: [
    "~/Library/Application Support/PulseBar",
    "~/Library/Caches/top.pulsebar.app",
    "~/Library/Caches/top.pulsebar.app.sparkle",
    "~/Library/HTTPStorages/top.pulsebar.app",
    "~/Library/Preferences/top.pulsebar.app.plist",
  ]
end
