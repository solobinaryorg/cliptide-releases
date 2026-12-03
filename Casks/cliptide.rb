cask "cliptide" do
  version "1.0.0"
  sha256 "68ab2b98b378fe77045f1e3cdb7d4d32ba0bc5f2041b2b596628a348fb62b7dd"

  url "https://github.com/solobinaryorg/cliptide-releases/releases/download/v#{version}/Cliptide-#{version}.dmg"
  name "Cliptide"
  desc "Local-first macOS clipboard manager with Menu Bar, floating HUD, and dense List view"
  homepage "https://solobinary.com/apps/cliptide"

  livecheck do
    url "https://raw.githubusercontent.com/solobinaryorg/cliptide-releases/main/appcast.xml"
    strategy :sparkle
  end

  auto_updates true
  depends_on macos: ">= 26.0"
  depends_on arch: :arm64

  app "Cliptide.app"

  zap trash: [
    "~/Library/Application Support/Cliptide",
    "~/Library/Caches/com.builtbydeveloper.clipboard",
    "~/Library/Caches/com.builtbydeveloper.cliptide",
    "~/Library/Caches/com.solobinary.cliptide",
    "~/Library/HTTPStorages/com.builtbydeveloper.clipboard",
    "~/Library/HTTPStorages/com.solobinary.cliptide",
    "~/Library/Preferences/com.builtbydeveloper.clipboard.plist",
    "~/Library/Preferences/com.builtbydeveloper.cliptide.plist",
    "~/Library/Preferences/com.solobinary.cliptide.plist",
    "~/Library/Saved Application State/com.builtbydeveloper.clipboard.savedState",
  ]
end
