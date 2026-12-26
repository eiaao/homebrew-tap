# PulseBar Homebrew tap

[PulseBar](https://pulsebar.top/) for Mac: AI subscription quotas and token usage in the menu bar. Requires macOS 15 or later, Apple silicon or Intel.

```sh
brew install --cask eiaao/tap/pulsebar
```

- **Already installed by hand?** Quit PulseBar and add `--force`. It replaces the copy in `/Applications` and keeps your data. Delete copies kept anywhere else.
- **Updates:** use either PulseBar's own "Update and restart" or `brew upgrade`. Homebrew skips the app when it is already up to date. A new release can take a few hours to reach this tap.
- **Uninstall:** `brew uninstall --cask pulsebar` keeps your data; add `--zap` to move it to the Trash as well. Homebrew cannot remove API keys and the sync code from the keychain. This does:

  ```sh
  while security delete-generic-password -s com.local.pulsebar.quota >/dev/null 2>&1; do :; done
  ```

## 中文

[PulseBar](https://pulsebar.top/) Mac 版：在菜单栏看 AI 套餐额度和 token 用量。要求 macOS 15 或更新，Apple 芯片和 Intel 都行。安装命令见上。

- **已经手动装过**：先退出 PulseBar，安装命令加 `--force`，会换掉 `/Applications` 里的那份，数据保留。放在别处的旧应用请自己删掉。
- **更新**：在应用里点“更新并重启”，或者 `brew upgrade`，都行。应用已经是新版时 Homebrew 会跳过。新版发布后，这里可能晚几小时跟上。
- **卸载**：`brew uninstall --cask pulsebar` 保留数据；加 `--zap` 把数据也移到废纸篓。钥匙串里的 API key 和同步码 Homebrew 删不了，用上面那条 `security` 命令删。
