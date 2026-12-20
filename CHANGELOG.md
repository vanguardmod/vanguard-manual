# Changelog

All notable changes to the **VanguardMod manual** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Manual versions are independent of mod versions; each entry names the mod
version it describes where that matters.

Every change to the book, the cvar pages or the build adds a line under
`[Unreleased]`. On release, that section is renamed to the new version and
the release workflow uses it as the GitHub Release description.

> This is the public edition of the manual. It documents the global ban
> list under its public names (`vg_banlist`, `vg_bl`, `vg_banlist_status`,
> `vg_banlist_refresh`). Official VanguardMod servers run additional
> protection that is not part of the public mod and not described here.
> This changelog starts fresh at the public baseline.

## [Unreleased]

## [0.23.3] — 2026-12-20

Describes mod **v0.25.3**.

### Added
- **New cvar pages `vg_map_ui_remap` and `vg_map_spotenemies`**, English
  and German: whether map scripts may replace menu graphics such as the
  mouse cursor, and whether covert ops reveal enemies on the compass.

### Changed
- **`cg_vgAdsOnAlt`**: the Alt Weapon key now aims with every pistol,
  silenced ones too; it no longer screws the silencer on or off.

## [0.23.2] — 2026-12-17

Describes mod **v0.25.2**.

### Added
- **New cvar page `vg_tie_limit`**, English and German: minutes after the
  timelimit until a map without a leading team ends as a draw.

## [0.23.1] — 2026-12-16

Describes mod **v0.25.1**.

### Changed
- **Players with the original ET 2.60b**, English and German: chapter
  "Installation" and Appendix C explain the new values of `g_guidCheck`
  (`1` lets 2.60b players without a GUID in, `2` refuses them), what is not
  stored for these players and that they can be banned by IP only.

## [0.23.0] — 2026-12-15

Describes mod **v0.25.0**.

### Removed
- **Dev functions removed**, English and German: mod v0.25.0 (stable)
  no longer has the developer and diagnostic functions, so the manual no
  longer documents them. Removed cvar pages: `vanguard_dev`,
  `vanguard_hitbox_debug`, `vanguard_diag_dump`, `cg_vanguardDevHitboxes`,
  `cg_vanguardDevMultibox`, `cg_vanguardDevAlpha` (the client hitbox
  overlay). The hitbox chapter's "Diagnostics" section (id
  `multiregion-diagnostics` kept) now says that they are gone and points
  to the stock ET: Legacy cheat cvars; its sub-ids `_vg_diag_lines` and
  `_vg_diag_dump_block` are gone. The installation check uses
  `vanguard_hitbox_mode` instead of the `VG_DIAG` stream, Appendix A's
  `scrim` profile no longer switches diagnostics on, Appendix C and the
  see-also lists no longer link the removed pages.
  *Deutsch:* **Entwicklerfunktionen entfernt:** Die Seiten der sechs
  Dev-Cvars und der Abschnitt zur Trefferdiagnose sind weg (die Id
  `multiregion-diagnostics` bleibt mit einem Hinweis), die
  Installationsprüfung nutzt `vanguard_hitbox_mode`.

### Added
- **Juggernaut**, English and German: new section in the chapter "Cup
  Mode vs Fun Mode" (start by cvar, `!mode`, vote, the vote page's third
  GAME MODE row and the admin FUN panel's JUGGERNAUT button, a map; the
  crown, buffs and heavy weapon, the killer inherits, score and winner,
  `VG_Jug:` log lines, settings table) and the 12 `vg_mode_jug_*` cvar
  pages.
  *Deutsch:* Juggernaut: neuer Abschnitt und die 12 Cvar-Seiten.
- **Reference pages for the game modes**, English and German: the cvar
  page `vg_mode` (the game-mode switch, all built-in modes), the 35
  `vg_mode_ft_*` and 65 `vg_mode_bp_*` cvar pages, the client cvars
  `cg_vgFtHud`, `cg_vgFtCam`, `cg_vgBpHud` and the command pages
  `vg_bp_place` and `vg_bp_drop`. The settings tables of Juggernaut,
  Freeze Tag and Blueprint link every cvar.
  *Deutsch:* Referenzseiten für `vg_mode`, alle Freeze-Tag- und
  Blueprint-Cvars, die drei Client-Cvars und die Befehle `vg_bp_place` /
  `vg_bp_drop`.
- **Aim down sights**, English and German: new fun-mode section
  (`vg_fun_ads`, `_spread`, `_speed`, `_zoom`, `_time`, `_weapons` with
  the weapon groups, the Alt Weapon key and `+vg_ads`, the player options
  `cg_vgAdsToggle`, `cg_vgAdsSensitivity`, `cg_vgAdsCrosshair`,
  `cg_vgAdsOnAlt`, sight poses, `!insanity ads`, the admin FUN button)
  with cvar pages.
  *Deutsch:* Zielen über Kimme und Korn: neuer Abschnitt mit allen
  Server- und Client-Cvars.
- **Fire support with no charge cost** (`vg_fun_nocharge_firesupport`,
  `!insanity firesupport`, the admin FIRE SUPPORT buttons) and the
  **`/vg_drop` self-pickup grace** (`vg_fun_drop_self_grace`), English
  and German, with cvar pages.
  *Deutsch:* Feuerunterstützung ohne Aufladekosten und die Schonfrist
  nach `/vg_drop`, mit Cvar-Seiten.
- **Bot freeze**, English and German: `vg_bot_freeze` (cvar page),
  `!bot freeze` in the `!bot` table and the admin menu's BOT FREEZE page;
  the FUN panel description names the GAME MODE, AIM DOWN SIGHTS and
  FIRE SUPPORT buttons.
  *Deutsch:* Bots einfrieren: Cvar-Seite, `!bot freeze` und die
  Admin-Seite EINFRIEREN.
- **Upgrading to v0.25.0** (installation chapter), English and German:
  dev functions removed, the new features (all off by default), the ban
  list re-checked every 60 s, cup configs with `sv_wh_active 1`, the fix
  for `ref referee` / `ref unreferee` / `ref surrender` from the server
  console, the startup banner, scoreboard medal icons, the redesigned
  `+stats` window (PLAYER STATS), the debriefing chat and German STATISTIK
  fixes. "Client requirements" describes what ET: Legacy clients get since
  the `etLegacyClient` fix.
  *Deutsch:* Abschnitt „Upgrade auf v0.25.0“ mit allen Änderungen für
  Betreiber und Spieler; „Voraussetzungen für den Client“ beschreibt die
  wieder funktionierende Erkennung von ET:-Legacy-Clients.
- **Appendix B pinned to the mod source again** (build): `MOD_SOURCE`
  (`latest` or `<mod tag> <commit sha>`, read by `tools/mod_source.py`
  with unit tests) decides which mod source `make reference`, CI and the
  release build Appendix B from, so the manual released before the mod
  tag carries the right Appendix B and its `-reference.json` passes the
  mod's packaging check. The generator reads the settings tables of the
  game modes, macro names, `va("%d")` defaults and console dispatcher
  commands again and marks internal names; `web-bundle.yml` replaces only
  the web bundles, never the release PDFs.
  *Deutsch:* Anhang B wird wieder aus der in `MOD_SOURCE` festgelegten
  Mod-Quelle gebaut; der Generator erkennt die Einstellungstabellen der
  Spielmodi wieder.
- Freeze Tag, English and German: new section "Freeze Tag" in the
  chapter "Cup Mode vs Fun Mode" for the game mode of mod v0.25.0
  (`vg_mode freezetag`): how to start it (cvar, `!mode`, vote, the
  vote page's and the admin FUN panel's FREEZE TAG button, a map), a
  round, frozen players, thawing a team mate, weapons / teams / XP,
  admin command and `VG_FT:` log lines, the 35 `vg_mode_ft_*` settings
  and the two player options `cg_vgFtHud` / `cg_vgFtCam` with defaults
  and ranges, and why the defaults were chosen (medic syringe boost,
  rounds instead of objectives, everybody respawns each round; all
  changeable).
  *Deutsch:* Freeze Tag: neuer Abschnitt „Freeze Tag“ im Kapitel „Cup-Mode
  vs. Fun-Mode“ mit Start, Rundenablauf, Einfrieren, Auftauen,
  Waffen / Teams / XP, Admin-Befehl und Log, allen Einstellungen und
  den Gründen für die Standardwerte.
- Blueprint, English and German: new section "Blueprint" in the chapter
  "Cup Mode vs Fun Mode", after Freeze Tag, for the game mode of mod
  v0.25.0 (`vg_mode blueprint`): how to start it (cvar, `!mode`, vote,
  the vote page's and the admin FUN panel's BLUEPRINT button, a map), the
  race, the Foundry, carrying salvage, building, sabotage, the power-on,
  spawns / weapons / XP / HUD, layouts and the admin command
  `/vg_bp_place` (with a five-step workflow for a new map), `/vg_bp_drop`,
  the `VG_BP:` log lines, the 65 `vg_mode_bp_*` settings and the player
  option `cg_vgBpHud` with defaults and ranges, and why the defaults were
  chosen (30-second power-on countdown and dynamite as a second sabotage
  tool are the project owner's choices; catch-up salvage, where only kills
  of the leading team's players drop salvage, comes from the balance pass
  on the test server; all changeable).
  *Deutsch:* Blueprint: neuer Abschnitt „Blueprint“ im Kapitel „Cup-Mode
  vs. Fun-Mode“ mit Start, Rennen, Foundry, Schrott tragen, Bauen,
  Sabotage, Einschalten, Spawns / Waffen / XP / HUD, Layouts und
  `/vg_bp_place`, Log, allen Einstellungen und den Gründen für die
  Standardwerte (Aufhol-Schrott: nur Abschüsse von Spielern des führenden
  Teams lassen Schrott fallen).
- Engine anti-wallhack, English and German: new section "Engine
  anti-wallhack: recommended settings" in the installation chapter
  (`sv_wh_active 1`, `sv_wh_bbox_horz 36`, `sv_wh_bbox_vert 68`; why the
  engine's default box 60 x 100 hides players behind bunker slits, the
  measured effect on battery and oasis with ETLegacy 2.86.2, the
  alternative `sv_wh_active 0` and the engine's lean bug), new cvar
  pages `sv_wh_active`, `sv_wh_bbox_horz`, `sv_wh_bbox_vert` (group
  "Anti-wallhack" in the inherited cvars), and Appendix C rows with the
  engine's real range (20–100 / 40–150, it said 10–200), the
  recommendation and links to the new pages.
  *Deutsch:* Anti-Wallhack der Engine: neuer Abschnitt mit den
  empfohlenen Einstellungen, Begründung, Messwerten, Alternative und
  dem Lehnen-Fehler der Engine; neue Cvar-Seiten für die drei Cvars;
  Anhang C mit dem echten Wertebereich und Links.
- Neutral wording for the protection of the official servers, English
  and German: the book says only that official VanguardMod servers run
  additional protection that is not part of the public mod. Ban texts
  speak of the global ban list and global bans. The config builder tab
  list in Appendix A matches the public builder (17 tabs). The leak
  guard in CI is now strict.
  *Deutsch:* neutrale Formulierung für den Schutz der offiziellen
  Server; Bann-Texte sprechen von der globalen Bannliste und globalen
  Banns; Tab-Liste des Config-Builders (17 Tabs); strenger Leak-Guard.
- Public baseline of the VanguardMod manual, English and German: the mod
  overview and installation, the multi-region hitbox, Cup and Fun Mode,
  the full cvar and command reference, the admin system, the global ban
  list (chapter "Global ban list"; cvars `vg_banlist` / `vg_bl`, commands
  `vg_banlist_status` / `vg_banlist_refresh`), the website chapter, the
  server tools appendix and the generated reference (Appendix B).

### Changed
- Boot banner (installation chapter, EN + DE): the v0.25.0 banner
  (`VANGUARDMOD <version>`, `Info:`, `Mode: cup|fun`, plain text); the fun
  chapter names `Mode: cup` / `Mode: fun`.
  *Deutsch:* Start-Banner von v0.25.0.
- No charge cost (section and cvar page `vg_fun_nocharge`, EN + DE): the
  airstrike and artillery team limits are not simply "in force" with no
  charge cost; the new fire-support budget decides. The key-bindings
  table lists *Aim Down Sights* (`+vg_ads`), `vg_adminmenu` the new
  `freeze` page, and the FUN panel description the third and fourth
  insanity rows and the GAME MODE rows (the screenshots predate them).
  *Deutsch:* Korrektur zu „Keine Aufladekosten“; neue Zeilen in der
  Tastenbelegung, bei `vg_adminmenu` und im FUN-Panel.
- FastDL troubleshooting (EN + DE): the egg warning and the German
  `curl -I` check are literal text, so the PDF build no longer stops on
  the `...` inside a URL ("failed to parse formatted text").
  *Deutsch:* FastDL: Warnzeile und `curl`-Prüfung als wörtlicher Text,
  ohne Fehler im PDF-Build.
- `fs_game` and `mapname` pages (EN + DE): a stray `+` after the
  `serverinfo` example showed as text.
  *Deutsch:* ein überzähliges `+` auf den Seiten `fs_game` und `mapname`.
- FastDL (chapter "FastDL", EN + DE; cvar pages `sv_wwwBaseURL`,
  `sv_wwwDownload`): the web space must serve **plain HTTP without a
  redirect**, and every example uses `http://`. Stock ET 2.60b clients ship
  libcurl 7.12.2 without SSL and follow no redirects, so with `https://`
  (or an HTTP-to-HTTPS redirect) they got `wwwdl fail` and fell back to the
  slow UDP download, or an error with `sv_wwwDlDisconnected 1`. The old
  text ("HTTPS is recommended; a redirect does no harm") held for ET:
  Legacy clients only. New section "Plain HTTP, no redirect", two new
  troubleshooting rows, and the egg v1.3.4 behaviour (http for the game,
  start-time check). / FastDL (Kapitel „FastDL“, EN + DE; Cvar-Seiten): der
  Webspace muss **normales HTTP ohne Weiterleitung** ausliefern, alle
  Beispiele nutzen `http://`; 2.60b-Clients haben kein TLS und folgen
  keinen Weiterleitungen.
- Global ban list chapter (English and German), "Keeping the list
  current": the server now notices a changed list file within a minute
  and drops newly listed players without a map change. The chapter names
  the fetchers (the Pterodactyl egg with `VG_BANLIST` / `VG_BANLIST_URL`,
  and `banlist/fetch-banlist.sh` from vanguard-tools for cron or a
  systemd timer). The manual download now uses the working URL
  `https://vanguardmod.com/api/v1/banlist` with an atomic move; the old
  `/banlist.txt` and `/banlist.serial` URLs do not exist. It also says
  not to copy `banlist.serial` or `banlist.good` (the server's own copy
  of the last valid list, which keeps bans across a map change when
  `banlist.txt` is bad). `vg_banlist_refresh` is now described as
  optional (mod v0.25.0).
  *Deutsch:* Kapitel „Globale Bannliste“, Abschnitt „Die Liste aktuell
  halten“: Der Server übernimmt eine geänderte Listendatei innerhalb
  einer Minute und trennt neu gelistete Spieler ohne Kartenwechsel. Das
  Kapitel nennt Egg und `fetch-banlist.sh`, zeigt die funktionierende URL
  `https://vanguardmod.com/api/v1/banlist` und sagt, dass
  `banlist.serial` und `banlist.good` nicht kopiert werden.
