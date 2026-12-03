# Cliptide Releases & Homebrew Distribution

[![Latest Release](https://img.shields.io/github/v/release/solobinaryorg/cliptide-releases?label=latest&color=007AFF)](https://github.com/solobinaryorg/cliptide-releases/releases/latest)
[![Homebrew Cask](https://img.shields.io/badge/Homebrew-solobinaryorg%2Ftap%2Fcliptide-blue)](https://github.com/solobinaryorg/homebrew-tap)
[![Platform](https://img.shields.io/badge/Platform-macOS%2026.0%2B%20%28Apple%20Silicon%29-black)](https://solobinary.com/apps/cliptide)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20Local%20%7C%20Zero%20Telemetry-green)](https://solobinary.com/apps/cliptide/privacy)

Official public release repository and Homebrew distribution channel for **[Cliptide](https://solobinary.com/apps/cliptide)** — the best native clipboard manager for Mac.

---

## ⚡ Installation

### Option 1: Homebrew (Recommended)

Install with a single command via the official Solo Binary Homebrew tap:

```bash
brew install --cask solobinaryorg/tap/cliptide
```

Or add the tap first:

```bash
brew tap solobinaryorg/tap
brew install --cask cliptide
```

### Option 2: Direct DMG Download

Download the latest signed and notarized `.dmg` installer directly from [GitHub Releases](https://github.com/solobinaryorg/cliptide-releases/releases/latest):

1. Download **`Cliptide-1.0.0.dmg`**
2. Double-click the DMG and drag **Cliptide** into your **Applications** folder.
3. Launch Cliptide. The icon will appear in your Menu Bar.

---

## 🔄 Automatic & Manual Updates

Cliptide supports two seamless update paths:

1. **In-App Automatic Updates (Powered by Sparkle 2)**:
   - **Background Updates:** Cliptide checks for signed updates automatically in the background. When an update is ready, it presents release notes and prompts to relaunch.
   - **Manual Check:** Click the Cliptide Menu Bar icon → **Check for Updates…** or open **Settings → About → Check for Updates**.
2. **Homebrew Upgrade**:
   ```bash
   brew update && brew upgrade --cask cliptide
   ```

---

## 🛡️ Security, Code Signing & Verification

- **Apple Notarization**: Every release is built with Hardened Runtime enabled, signed with an Apple Developer ID certificate, and notarized by Apple.
- **Sparkle EdDSA Verification**: In-app updates are cryptographically verified using EdDSA (Ed25519) public key signatures before installation.
- **SHA-256 Checksum**: Every release artifact publishes a verifiable `.sha256` checksum.

To verify a downloaded DMG locally:
```bash
shasum -a 256 Cliptide-1.0.0.dmg
```

---

## 🧹 Complete Uninstallation

To remove Cliptide and all local cached data completely:

```bash
brew uninstall --zap --cask cliptide
```

Or remove manually:
```bash
rm -rf /Applications/Cliptide.app
rm -rf ~/Library/Application\ Support/Cliptide
rm -rf ~/Library/Caches/com.builtbydeveloper.clipboard
rm -rf ~/Library/Preferences/com.builtbydeveloper.clipboard.plist
```

---

## 🔗 Useful Links

- **Website**: [solobinary.com/apps/cliptide](https://solobinary.com/apps/cliptide)
- **User Guide**: [solobinary.com/apps/cliptide/guide](https://solobinary.com/apps/cliptide/guide)
- **Bug Reports**: [solobinary.com/report-bug?app=cliptide](https://solobinary.com/report-bug?app=cliptide)
- **Changelog**: [solobinary.com/apps/cliptide/changelog](https://solobinary.com/apps/cliptide/changelog)
