cask "pulsebar" do
  version "0.0.0"
  sha256 "0000000000000000000000000000000000000000000000000000000000000000"

  url "https://github.com/eiaao/PulseBar/releases/download/v#{version}/PulseBar-#{version}-macos-universal.dmg",
      verified: "github.com/eiaao/PulseBar/"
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
