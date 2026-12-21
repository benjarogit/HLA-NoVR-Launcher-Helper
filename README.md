# HLA-NoVR-Launcher-Helper · Community

[Deutsch](README.de.md) · [Upstream](https://github.com/HLANoVR/HLA-NoVR-Launcher-Helper)

**Community preview** · [Development branch](https://github.com/benjarogit/HLA-NoVR-Launcher-Helper/tree/codex/develop) · [Steam setup](https://github.com/benjarogit/HLA-NoVR/blob/main/docs/community.md) · [AnkerGames Linux v20](https://github.com/benjarogit/ankergames-linux-wrapperfix.ofme/blob/alyx-linux-v20/docs/en/games/half-life-alyx.md)

The helper sends Pause directly to the Alyx window on X11, waits between window checks and keeps the existing launcher if an update file is missing. Build it alongside the launcher.

Use `main` for verified community changes. New work stays on `codex/develop` until checked. Linux v20 is a separate wrapper release. Windows testing of the combined fork is pending.

## Install beside the launcher

1. Build with `cmake -S . -B build` and `cmake --build build --config Release`.
2. Run `cmake --install build --config Release --prefix stage`.
3. Copy the file from `stage/bin` beside the launcher. Keep the installed name.

| System | Launcher | Helper |
|---|---|---|
| Linux (X11) | `HLA-NoVR-Launcher-Linux` | `HLA-NoVR-Launcher-Helper-Linux` |
| Windows | `HLA-NoVR-Launcher.exe` | `HLA-NoVR-Launcher-Helper.exe` |

The launcher falls back to the default menu if it cannot find the helper. MinGW builds link the compiler runtime statically.

[Upstream issues](https://github.com/HLANoVR/HLA-NoVR-Launcher-Helper/issues) · [Pull requests](https://github.com/HLANoVR/HLA-NoVR-Launcher-Helper/pulls) · [Workshop support and community reports](https://github.com/benjarogit/HLA-NoVR/blob/main/docs/community.md#workshop)

The original instructions below refer to upstream.

---

# HLA-NoVR-Launcher-Helper
Helper application for the Half-Life: Alyx NoVR Launcher

## If a launcher update fails

The helper keeps the installed executable as a hard link ending in `.rollback` while starting its replacement. If the operating system refuses to start the new file, the helper restores the previous executable. A crash after startup is outside this check.

If a backup already exists, or the directory does not support hard links, automatic replacement stops. Keep the backup. Close the launcher and helper and extract a known working pair into a fresh writable folder.
