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

### Added
- Public baseline of the VanguardMod manual, English and German: the mod
  overview and installation, the multi-region hitbox, Cup and Fun Mode,
  the full cvar and command reference, the admin system, the global ban
  list (chapter "Global ban list"; cvars `vg_banlist` / `vg_bl`, commands
  `vg_banlist_status` / `vg_banlist_refresh`), the website chapter, the
  server tools appendix and the generated reference (Appendix B).
