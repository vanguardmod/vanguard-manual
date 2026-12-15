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

### Changed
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
  optional. This describes the mod change from the next release; merge
  with that release.
  *Deutsch:* Kapitel „Globale Bannliste“, Abschnitt „Die Liste aktuell
  halten“: Der Server übernimmt eine geänderte Listendatei innerhalb
  einer Minute und trennt neu gelistete Spieler ohne Kartenwechsel. Das
  Kapitel nennt Egg und `fetch-banlist.sh`, zeigt die funktionierende URL
  `https://vanguardmod.com/api/v1/banlist` und sagt, dass
  `banlist.serial` und `banlist.good` nicht kopiert werden.

### Added
- Freeze Tag, English and German: new section "Freeze Tag" in the
  chapter "Cup Mode vs Fun Mode" for the game mode of mod v0.25.0
  (`vg_mode freezetag`): how to start it (cvar, `!mode`, vote, the
  vote page's and the admin FUN panel's FREEZE TAG button, a map), a
  round, frozen players, thawing a team mate, weapons / teams / XP,
  admin command and `VG_FT:` log lines, the 35 `vg_mode_ft_*` settings
  and the two player options `cg_vgFtHud` / `cg_vgFtCam` with defaults
  and ranges, and why the defaults were chosen (medic syringe boost,
  rounds instead of objectives, everybody respawns each round; all
  changeable). Screenshots follow with the mod release.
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
  on the test server; all changeable). Screenshots
  follow with the mod release.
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
