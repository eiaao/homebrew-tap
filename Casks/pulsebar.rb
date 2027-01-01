cask "pulsebar" do
  version "0.3.4"
  sha256 "869ce83eac1127fba0b6f1e782ca3eb31c6886041e736fcf752811fb57b10023"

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
