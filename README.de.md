# HLA-NoVR-Launcher-Helper · Community

[English](README.md) · [Originalprojekt](https://github.com/HLANoVR/HLA-NoVR-Launcher-Helper)

**Community-Vorschau** · [Entwicklungszweig](https://github.com/benjarogit/HLA-NoVR-Launcher-Helper/tree/codex/develop) · [Steam-Einrichtung](https://github.com/benjarogit/HLA-NoVR/blob/main/docs/community.de.md) · [AnkerGames Linux v20](https://github.com/benjarogit/ankergames-linux-wrapperfix.ofme/blob/alyx-linux-v20/docs/de/games/half-life-alyx.md)

Der Helper sendet Pause unter X11 gezielt an das Alyx-Fenster, wartet zwischen Fensterabfragen und behält bei fehlender Update-Datei den bisherigen Launcher. Er gehört zum Launcher.

Auf `main` liegen die geprüften Community-Änderungen. Neue Änderungen bleiben bis zur Prüfung auf `codex/develop`. Linux v20 ist ein separates Wrapper-Release. Der gemeinsame Windows-Test der drei Forks steht noch aus.

## Neben dem Launcher installieren

1. Baue den Helper mit `cmake -S . -B build` und `cmake --build build --config Release`.
2. Führe `cmake --install build --config Release --prefix stage` aus.
3. Kopiere die Datei aus `stage/bin` neben den Launcher. Behalte den installierten Namen bei.

| System | Launcher | Helper |
|---|---|---|
| Linux (X11) | `HLA-NoVR-Launcher-Linux` | `HLA-NoVR-Launcher-Helper-Linux` |
| Windows | `HLA-NoVR-Launcher.exe` | `HLA-NoVR-Launcher-Helper.exe` |

Fehlt der Helper, verwendet der Launcher das Standardmenü. Bei MinGW wird die Compiler-Laufzeit statisch eingebunden.

[Offene Issues](https://github.com/HLANoVR/HLA-NoVR-Launcher-Helper/issues) · [Pull Requests](https://github.com/HLANoVR/HLA-NoVR-Launcher-Helper/pulls) · [Workshop und Rückmeldungen](https://github.com/benjarogit/HLA-NoVR/blob/main/docs/community.de.md#workshop)

Die Downloadlinks der englischen Originalanleitung führen zum Originalprojekt.

## Wenn die Aktualisierung fehlschlägt

Der Helper sichert den installierten Launcher beim Austausch mit einem Hardlink mit der Endung `.rollback`. Lehnt das Betriebssystem den Start der neuen Datei ab, stellt der Helper die vorherige Datei wieder her. Einen späteren Absturz erkennt diese Prüfung nicht.

Existiert bereits eine Sicherung oder unterstützt der Ordner keine Hardlinks, stoppt der automatische Austausch. Behalte die Sicherung. Beende Launcher und Helper und entpacke ein funktionierendes Paar in einen neuen Ordner mit Schreibzugriff.
