# Changelog

All notable changes to the **VanguardMod manual** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Manual versions are independent of mod versions; each entry names the mod
version it describes where that matters.

Every change to the book, the cvar pages or the build adds a line under
`[Unreleased]`. On release, that section is renamed to the new version and
the release workflow uses it as the GitHub Release description.

> This is the public edition of the manual. It is WolfGuard-free: it
> documents the global ban list under its public names only (`vg_banlist`,
> `vg_bl`, `vg_banlist_status`, `vg_banlist_refresh`) and carries no
> WolfGuard anti-cheat architecture. The WolfGuard admin manual is kept in
> the private WolfGuard project. This changelog starts fresh at the public
> baseline.

## [Unreleased]

### Added
- Public baseline of the VanguardMod manual, English and German: the mod
  overview and installation, the multi-region hitbox, Cup and Fun Mode,
  the full cvar and command reference, the admin system, the global ban
  list (chapter "Global ban list"; cvars `vg_banlist` / `vg_bl`, commands
  `vg_banlist_status` / `vg_banlist_refresh`), the website chapter, the
  server tools appendix and the generated reference (Appendix B).

### Changed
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
