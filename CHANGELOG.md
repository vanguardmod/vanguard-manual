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

### Added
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
