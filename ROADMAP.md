# VanguardMod Roadmap

Status as of **2026-12-20** (mod v0.25.4, manual v0.23.3, config builder v0.23.3). This file tracks what is released, what comes
next and what is planned across the public `vanguardmod` repositories.

<!-- How this file is kept current (why: the first version sat untouched
     from 2026-12-04 while seven mod releases shipped, so it described
     PRs that had long been merged):
     - Update it with every release of the mod, the manual or a server
       tool: move the shipped items to "Released", start the next list.
     - The README guardian sweep checks it too (workspace checklist
       README-CHECKLIST.md): the date is recent and the "Next release"
       list matches the merged and open PRs.
     - Build it from facts (gh release list, gh pr list --state all,
       RELEASE_NOTES.md "Unreleased", the CHANGELOGs), not from memory.
     - Public repository: the protection of the official servers is
       mentioned only in neutral words ("official servers run additional
       protection that is not part of the public mod"), never by name and
       never how it works; the public global ban list keeps its public
       names. Nothing from private repos. The leak guard in CI enforces
       this. -->

**How this roadmap is maintained:** it is updated with every release and
checked by the README sweep that runs after each batch of changes, so the
date above and the "Next release" list follow the merged and open pull
requests.

Legend: ✅ done (merged) · 🚧 in progress (open or draft PR, or not merged
yet) · ⏳ waiting for assets · ⬜ planned · 💤 idea / deferred · ❌ rejected

---

## Overall

| Milestone | Target | Status |
|---|---|---|
| Phase 0: foundation (build and release pipeline, branding) | 2026 | ✅ |
| Phase 1: playable mod (Cup and Fun mode, admin system, global ban list, manual, server tools) | 2026 | 🚧 we are here |
| Public alpha | Q4 2026 | ⬜ |
| Public beta with the official-server protection | 2027 | ⬜ |

The mod stays at v0.x (alpha) until the public release.

---

## Released

The GitHub Releases of the public repositories start with mod v0.24.1,
manual v0.22.2, config-builder v0.22.1 and stats-shipper v0.2.0; older
versions are listed for history (details in the release notes and
changelogs).

### Mod ([vanguard-mod](https://github.com/vanguardmod/vanguard-mod))

Full notes per version: [`docs/RELEASE_NOTES.md`](https://github.com/vanguardmod/vanguard-mod/blob/main/docs/RELEASE_NOTES.md)
and the [GitHub Releases](https://github.com/vanguardmod/vanguard-mod/releases).

| Version | Date | Content |
|---|---|---|
| [v0.25.4](https://github.com/vanguardmod/vanguard-mod/releases/tag/v0.25.4) | 2026-12-20 | Bugfix release: players the server's anti-wallhack hides no longer appear on your own position on the compass and the command map; no new cvars, bundles manual v0.23.3 |
| [v0.25.3](https://github.com/vanguardmod/vanguard-mod/releases/tag/v0.25.3) | 2026-12-20 | Bugfix release: maps can no longer change the mouse cursor (`vg_map_ui_remap`), the server browser joins the selected server, aim down sights with the silenced pistols, no more "ghost" enemies on the compass (`vg_map_spotenemies`), `+stats` / `+topshots` / `+objectives` no longer cover each other |
| [v0.25.2](https://github.com/vanguardmod/vanguard-mod/releases/tag/v0.25.2) | 2026-12-17 | Bugfix release: mistakes in a map no longer stop the server (tested with 2994 maps from wolffiles.eu), new `vg_tie_limit` ends maps with a tied score |
| [v0.25.1](https://github.com/vanguardmod/vanguard-mod/releases/tag/v0.25.1) | 2026-12-16 | Bugfix release for v0.25.0: map downloads at a map change, server crash at the end of some maps, ET 2.60b players can join again (`g_guidCheck`), bots keep the team of the game mode, waypoints for teuthonia_final and 1v1dm |
| [v0.25.0](https://github.com/vanguardmod/vanguard-mod/releases/tag/v0.25.0) | 2026-12-15 | Game modes Juggernaut, Freeze Tag and Blueprint (vote page and admin FUN buttons), aim down sights (`vg_fun_ads`, also on the Alt Weapon key), bot freeze (`vg_bot_freeze`, `!bot freeze`, BOT FREEZE page), more fire support with no charge cost, `vg_fun_drop_self_grace`, medal icons and a new `+stats` window, startup banner, ET: Legacy clients recognised again, ban list re-checked every 60 s, cup configs with `sv_wh_active 1`, fix for `ref referee` from the server console; dev functions removed |
| [v0.24.1](https://github.com/vanguardmod/vanguard-mod/releases/tag/v0.24.1) | 2026-12-09 | Bugfix release for v0.24.0: the German map veto panel and the veto / knife round messages name both teams correctly |
| v0.18.0 – v0.24.0 | 2026-12-07 – 2026-12-09 | New menus and the game-mode framework (Gun Game, Zombie, Trickjump, Last Man Standing, 1v1 Duel, One in the Chamber, Lua modes), configurable in-game chat, IPv6 players, pause cooldown, 6on6 config, knife round, map veto and fun movement; details in the release notes |
| v0.17.0 | 2026-12-06 | New main menu "server hub": quick-join cards for the official FUN, CUP and INSANITY servers with live map / players / ping, news from the changelog, Discord and status boxes, UPDATE AVAILABLE badge, German buttons; trip mines are armed with the pliers like a landmine (`vg_fun_tripmines_pliers`, default 1) |
| v0.16.0 | 2026-12-06 | Hide 'n Seek fun mode (`vg_fun_hns`, `!hns`), rotating server banners (`!banner`, BANNERS page) and the in-game level editor (`!level`, LEVELS page), trip mines for engineers only on the landmine key 7 with the limbo tag and HUD count, the trip mine models (wall and hand) with the wire leaving from the igniter, zero-padded pk3 names (`vanguard_v000.016.000.pk3`), Discord link `vanguardmod.com/discord`; Pterodactyl needs egg v1.3.0 |
| v0.15.0 | 2026-12-06 | Key bindings page (Controls > VANGUARDMOD), XP save, prestige, skill rating and Lua in the release builds (own database `vg_progress.db`), dog tags in the scoreboard, +stats and the Soul Collector award, trip mines, `VG_Player` / `VG_Match` lines in games.log for stats tools, translated `!insanity` / `!war` messages |
| v0.14.0 | 2026-12-06 | Own artwork by wahke (dog tag models with a brighter allied tag, clip models, poison vignette), eleven more weapon wars, missile / mortar / killer cams, `!war` / `!insanity`, Venom rotary gun (once its assets are installed), `!bot` and the BOTS panel |
| v0.13.1 | 2026-12-06 | ESC menu and admin menu fixes (ADMIN entry clickable, full logo, wrapped results, bots no longer movable to the spectators) |
| v0.13.0 | 2026-12-06 | Fun-mode feature groups: items and classes, explosives and projectiles, sprees and insanity switches, play dead, poison syringes, dog tags; admin fun commands and the FUN panel |
| v0.12.0 | 2026-12-05 | Console-free admin panel, ESC menu ADMIN entry, hitbox accuracy |
| v0.11.1 | 2026-12-05 | Admin menu fixes |
| v0.11.0 | 2026-12-05 | Admin menu, German language, map-defined fun settings |
| v0.10.0 | 2026-12-05 | Fun-mode feature pack, admin system, global ban list |
| v0.9.0 | 2026-12-05 | Throwing knives |
| v0.8.1 | 2026-12-04 | Cup cvar rules, banner |
| v0.8.0 | 2026-12-04 | Builds for every platform |
| v0.7.4 | 2026-12-04 | Double-jump fixed, tunable fall damage, fast reload |
| v0.1.0 – v0.7.2.3 | 2026-04 – 2026-05 | Multi-region hitbox, Cup Mode foundation, `vg_fun` foundation, fall-damage profile, double-jump, hotfixes |

### Manual ([vanguard-manual](https://github.com/vanguardmod/vanguard-manual))

Changes per version: [`CHANGELOG.md`](CHANGELOG.md).

| Version | Date | Content |
|---|---|---|
| [v0.23.3](https://github.com/vanguardmod/vanguard-manual/releases/tag/v0.23.3) | 2026-12-20 | Mod v0.25.3: new cvar pages `vg_map_ui_remap` and `vg_map_spotenemies`, `cg_vgAdsOnAlt` aims with silenced pistols |
| [v0.23.2](https://github.com/vanguardmod/vanguard-manual/releases/tag/v0.23.2) | 2026-12-17 | Mod v0.25.2: new cvar page `vg_tie_limit` |
| [v0.23.1](https://github.com/vanguardmod/vanguard-manual/releases/tag/v0.23.1) | 2026-12-16 | Mod v0.25.1: ET 2.60b players without a GUID, new values of `g_guidCheck` |
| [v0.23.0](https://github.com/vanguardmod/vanguard-manual/releases/tag/v0.23.0) | 2026-12-15 | Mod v0.25.0: Juggernaut, Freeze Tag and Blueprint (sections, cvar and command pages), aim down sights, bot freeze and the BOT FREEZE page, fire support, `/vg_drop` grace, "Upgrading to v0.25.0", ban list kept current; dev functions removed; Appendix B pinned to the mod source again (`MOD_SOURCE`) |
| [v0.22.2](https://github.com/vanguardmod/vanguard-manual/releases/tag/v0.22.2) | 2026-12-10 | Mod v0.24.1; the first public edition, built from the public source (its changelog starts here) |
| v0.14.0 – v0.22.1 | 2026-12-07 – 2026-12-09 | Mod v0.18.0 – v0.24.0 |
| v0.13.0 | 2026-12-06 | Mod v0.17.0: main menu server hub (chapter 2, release-build screenshots), trip mine pliers arming (chapter 5, `vg_fun_tripmines_pliers`); Appendix B from the v0.17.0 release |
| v0.12.1 | 2026-12-06 | Mod v0.16.0 as released: real trip mine model, Hide 'n Seek hider view and release GIF, current Discord link and v0.16.0 labels in the screenshots; Appendix B from the v0.16.0 tag |
| v0.12.0 | 2026-12-06 | Mod v0.16.0: Hide 'n Seek, server banners and the level editor, trip mines for engineers (landmine key 7, limbo tag), zero-padded pk3 names, `sv_wwwDlDisconnected 1` |
| v0.11.0 | 2026-12-06 | Mod v0.15.0: key bindings, XP save / prestige / skill rating and Lua scripts, dog tag stats, trip mines; match stats with the stats-shipper |
| v0.10.0 | 2026-12-06 | Mod v0.14.0: weapon wars, cameras, `!war` / `!insanity`, Venom, `!bot`, poison vignette, own models; Pterodactyl, FastDL and automatic updates |
| v0.9.0 | 2026-12-06 | Mod v0.13.0 fun features and QA fixes |
| v0.8.0 | 2026-12-05 | Admin panel (mod v0.12.0) |
| v0.1.0 – v0.7.1 | 2026-12-04 – 2026-12-05 | Book in English and German, cvar and command pages, hitbox, fun mode, admin system, migration tables, website chapter |

### Server tools ([vanguard-tools](https://github.com/vanguardmod/vanguard-tools))

Changes per version: [`config-builder/CHANGELOG.md`](https://github.com/vanguardmod/vanguard-tools/blob/main/config-builder/CHANGELOG.md).

| Release | Date | Content |
|---|---|---|
| [config-builder v0.23.3](https://github.com/vanguardmod/vanguard-tools/releases/tag/config-builder-v0.23.3) | 2026-12-20 | Cvar database for mod v0.25.3 (also valid for v0.25.4, which adds no cvars): `vg_map_ui_remap`, `vg_map_spotenemies` |
| [config-builder v0.23.2](https://github.com/vanguardmod/vanguard-tools/releases/tag/config-builder-v0.23.2) | 2026-12-17 | Cvar database for mod v0.25.2: `vg_tie_limit` |
| [config-builder v0.23.1](https://github.com/vanguardmod/vanguard-tools/releases/tag/config-builder-v0.23.1) | 2026-12-16 | Cvar database for mod v0.25.1: `g_guidCheck` with three values, clearer `g_doWarmup` / `g_warmup` |
| [config-builder v0.23.0](https://github.com/vanguardmod/vanguard-tools/releases/tag/config-builder-v0.23.0) | 2026-12-15 | Cvar database for mod v0.25.0: Juggernaut, Freeze Tag, Blueprint, aim down sights, fire support, bot freeze; dev cvars removed (792 cvars) |
| [config-builder v0.22.1](https://github.com/vanguardmod/vanguard-tools/releases/tag/config-builder-v0.22.1) | 2026-12-10 | Cvar database for mod v0.24.1 (no cvar changes, 685 cvars) |
| config-builder v0.13.0 – v0.22.0 | 2026-12-06 – 2026-12-09 | Cvar databases for mod v0.17.0 – v0.24.0: game modes, chat, map veto and knife round, fun movement |
| [stats-shipper v0.2.0](https://github.com/vanguardmod/vanguard-tools/releases/tag/stats-shipper-v0.2.0) | 2026-12-10 | Game modes: the per-map `VG_Mode:` summary and per-mode player stats are sent with each match (mod v0.18.0+) |
| config-builder v0.12.0 | 2026-12-06 | Cvar database for mod v0.16.0: Hide 'n Seek, server banners, the level editor's `leveledit` right, trip mines engineer only |
| config-builder v0.11.0 | 2026-12-06 | Cvar database for mod v0.15.0: trip mines, `vg_progressdb`, XP save / prestige / skill rating / Lua no longer greyed out |
| config-builder v0.10.2 | 2026-12-06 | ET colour-code preview, war / insanity rights |
| config-builder v0.10.0 – v0.10.1 | 2026-12-06 | Native Go program (GUI and CLI) with the cvar search; Venom and `bot` rights for mod v0.14.0 |
| config-builder v0.9.1 | 2026-12-06 | Cvar search, greyed dependent cvars |
| config-builder v0.9.0 | 2026-12-06 | Mod v0.13.0 fun cvars, admin fun rights |
| config-builder v0.4.0 – v0.8.1 | 2026-12-04 – 2026-12-05 | Release binaries for all platforms, all ETLegacy server cvars, English/German UI, admin system and levels file editor, fun-mode cvars, cup cvar rules |
| stats-shipper v0.1.0 | 2026-12-06 | Sends finished matches from `games.log` to vanguardmod.com (Linux x86_64/aarch64); systemd unit for the official servers |
| `vanguard-update` | merged 2026-12-04 | Server updater, in the repository; no tagged release yet |

---

## Next release

The next mod release after v0.25.4 (number not fixed yet). Items are on
`main` (✅), in open pull requests (🚧), waiting for assets (⏳) or planned
(⬜). Details of merged mod work: `## Unreleased` in
[`docs/RELEASE_NOTES.md`](https://github.com/vanguardmod/vanguard-mod/blob/main/docs/RELEASE_NOTES.md).

| Item | Status | Pull requests |
|---|---|---|
| Screenshots of Juggernaut, Freeze Tag, Blueprint, aim down sights and the BOT FREEZE page in the manual (EN + DE) | ⬜ planned, the shots are in vanguard-media | vanguard-media#9 |
| Hitsounds per body region (sounds by wahke) | ⬜ backlog | – |
| Venom rotary gun assets (models, sounds); the code is released and switches itself on once they are installed | ⏳ assets pending | – |
| Trip mine sounds (wire, models and selection icon are delivered and shipped since v0.16.0; the sounds still use stock W:ET stand-ins) and the author credit for the delivered trip mine files | ⏳ assets / credit pending | – |
| Official servers (Cup, Fun, Insanity/War): server package with XP save, prestige and skill rating profiles | ✅ merged, ⬜ not deployed yet; profiles for mod v0.25.0 🚧 | server-tools#50, #53–#56, #66; vanguard-tools#11 |
| Official servers on the website home page | ✅ staging | website#21, docs#107 |

---

## Planned

### Mod

- ⬜ **Hitsounds per body region:** head, helmet, chest, stomach, groin,
  arm, hand, leg, knee, kill, headshot kill and team hit, with sounds by
  wahke.
- ⏳ **Venom and shotgun assets** (models, sounds) by wahke; the Venom code
  is released (v0.14.0) and switches itself on once they are installed.
- ⏳ **Announcer and effect sounds** (asset wishlist).
- ⬜ `/vg_link` sends the player name along with the link code.

### Known follow-ups

- ⬜ Omni-bot ignores kicked and guided projectiles.
- ⬜ The client's dynamite light and the bots assume a 30 s fuse, also when
  the fun mode changes it.
- ⬜ Bots knife in Weapon War.
- ⬜ etlded crashes with `logfile 2`.
- ⬜ BOTS panel fields refresh only when the panel is reopened.
- ⬜ Remove the `VG_DJ` double-jump diagnostic prints once the fix is
  confirmed on a live server.
- ⬜ Release notes v0.7.2.2: the date still says "TBD".
- ⬜ Main menu: the official server names (`fun.`, `cup.`,
  `insanity.vanguardmod.com`) and the CUP / INSANITY ports in
  `ui/vg_official_servers.txt` are provisional; confirm them once the
  servers and DNS records exist (no AAAA record needed, the hub connects
  over IPv4).
- ⬜ IPv6 clients are dropped by the game server ("Malformed IP in
  userinfo", upstream IPv4-only check in `g_client.c`); the main menu
  works around it with `connect -4`, the server browser does not.
- ⬜ Trip mines: defusing by an enemy engineer is not yet tested on a
  live server with two human players (bots do not place mines).

### Global ban list and official-server protection

Official VanguardMod servers run additional protection that is not part
of the public mod; this public roadmap tracks only what reaches players
and server operators.

- ✅ Global ban list: every server enforces a signed global ban list
  (v0.10.0). See the manual's "Global ban list" chapter.
- ⬜ Public beta with the official-server protection (2027).

### Website (vanguardmod.com)

- ⬜ Go live (the site still shows "Coming soon"); downloads, server list,
  leaderboards, player profiles, ban list and appeals are being built.
- ⬜ Online manual under `vanguardmod.com/{en,de}/docs`.

### Server tools

- ⬜ First tagged release of the updater `vanguard-update`.
- ⬜ Deploy the official servers (the package is merged, see above).

### Manual

- ⬜ Open owner items in the book: the stats dispatcher release, default
  temp-ban durations, appeal response times, data retention periods.

---

## Later / ideas

- 💤 Refined AABB short-circuit for the hitbox (tighter than the player box).
- 💤 Lag-spike z-velocity clamp (needs network-emulation tests).
- 💤 Profile-guided optimisation, if ever needed.
- 💤 Live match tracker on the website.
- 💤 Client warning `CG_EntityEvent() es->eventParm < GAMESOUND_MAX`: seen
  once, comes from unmodified upstream code, not reproduced.

Deferred indefinitely or rejected:

- 💤 Triple-jump, per-class jump height, class-based fall modifiers (against cup orthodoxy).
- 💤 Jump pads and other map entities.
- ❌ Capsule count 15 → 11 (would bring back the capsule-alignment bug).
