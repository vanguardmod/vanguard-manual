#!/usr/bin/env python3
"""Unit tests for the release-build check of tools/gen_reference.py.

Why these tests exist: Appendix C once described lua_modules, g_skillRating
and friends as working, although VanguardMod release builds compile them
out. The generator now derives which ETLegacy cvars a release build lacks
from the #ifdefs in g_cvars.c and the CMake flags of the release
workflows. That derivation is text parsing of YAML/CMake/C (stdlib only),
so a quiet regression would silently drop the warnings again. The tests
feed small, hand-written snippets shaped like the real mod files and check
the result; they need no network and no mod checkout.

Run: python3 -m unittest discover -s tools -p 'test_*.py'
(`make check` and the CI "Check editions" job run them.)
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_reference as g  # noqa: E402

# Shaped like src/game/g_cvars.c: rows inside #ifdef blocks, a nested
# block, an #else branch and a macro nothing defines (ALLOW_GSYNC).
G_CVARS = """\
static cvarTable_t gameCvarTable[] = {
	{ &g_always, "g_always", "1", 0, 0, qfalse, qfalse },
#ifdef FEATURE_LUA
	{ &lua_modules, "lua_modules", "", 0, 0, qfalse, qfalse },
#endif
#ifdef FEATURE_OMNIBOT
	{ &g_OmniBotPath, "omnibot_path", "x", 0, 0, qfalse, qfalse },
#ifdef ETLEGACY_DEBUG
	{ &g_allowBotSwap, "g_allowBotSwap", "0", 0, 0, qfalse, qfalse },
#endif
#endif
#ifdef FEATURE_MULTIVIEW
	{ &g_multiview, "g_multiview", "0", 0, 0, qfalse, qfalse },
#else
	{ &g_nomultiview, "g_nomultiview", "0", 0, 0, qfalse, qfalse },
#endif
#ifdef ALLOW_GSYNC
	{ &g_synchronousClients, "g_synchronousClients", "0", 0, 0, qfalse, qfalse },
#endif
	{ &g_xpSaver, "g_xpSaver", "0", 0, 0, qfalse, qfalse },
};
"""

# Shaped like src/db/db_sqlite3.c (engine registration).
DB_C = 'void DB_Init(void) { db_mode = Cvar_Get("db_mode", "2", CVAR_ARCHIVE); }\n'

CMAKE = """\
option(FEATURE_MULTIVIEW		"Enable multiview support (mod)"		ON)
option(FEATURE_DBMS				"Enable dbms support (sqlite3)"		ON)
cmake_dependent_option(FEATURE_LUA		"Enable Lua support (mod)"	ON "BUILD_SERVER_MOD" OFF)
cmake_dependent_option(FEATURE_RATING	"Enable skill rating (mod)"	ON "FEATURE_DBMS" OFF)
cmake_dependent_option(FEATURE_OMNIBOT	"Enable Omni-bot (mod)"		ON "( NOT MINGW AND WIN32 ) OR FORCE_OMNIBOT" OFF)
"""

# Shaped like .github/workflows/build-all.yml: a matrix job whose cmake
# call splices in matrix.cmake_args, and a packaging job without matrix.
BUILD_ALL = """\
jobs:
  build:
    strategy:
      matrix:
        include:
          - platform: linux-i386
            runner: ubuntu-22.04
            cmake_args: -DCROSS_COMPILE32=ON -DFEATURE_OMNIBOT=ON
          - platform: linux-armv7
            runner: ubuntu-22.04
            cmake_args: -DCROSS_COMPILE32=OFF -DFEATURE_OMNIBOT=OFF
    steps:
      - name: Configure
        run: |
          cmake -B build-mod \\
            ${{ matrix.cmake_args }} \\
            -DBUILD_MOD=ON -DFEATURE_LUA=OFF \\
            -DFEATURE_DBMS=OFF -DFEATURE_RATING=OFF
  package:
    steps:
      - run: |
          cmake -B build \\
            -DFEATURE_OMNIBOT=ON \\
            -DBUILD_MOD=ON -DFEATURE_LUA=OFF \\
            -DFEATURE_DBMS=OFF -DFEATURE_RATING=OFF
"""

BUILD_MACOS = """\
      - run: |
          cmake -B build-mod \\
            '-DCMAKE_OSX_ARCHITECTURES=x86_64;arm64' \\
            -DFEATURE_OMNIBOT=ON -DFORCE_OMNIBOT=ON \\
            -DFEATURE_LUA=OFF -DFEATURE_DBMS=OFF -DFEATURE_RATING=OFF
"""


# Shaped like the v0.15.0 stub: comment header, include, body only
# without FEATURE_DBMS (the real g_xp_saver.c is #ifdef FEATURE_DBMS).
GUARDED_STUB = """\
/*
 * g_xp_saver_stub.c - only used without FEATURE_DBMS.
 */
#include "g_local.h"

#ifndef FEATURE_DBMS
void G_XPSaver_Load(gclient_t *cl)  { (void)cl; }
#endif
"""

# v0.15.0 registers the mod's own database file in the game cvar table.
OWN_DB_ROW = '\t{ &vg_progressdb, "vg_progressdb", "vg_progress.db", 0, 0, qfalse, qfalse },\n};\n'


def sources(stub: bool = True, guarded: bool = False, own_db: bool = False) -> dict[str, str]:
    cvars = G_CVARS.replace("};\n", OWN_DB_ROW) if own_db else G_CVARS
    files = {"src/game/g_cvars.c": cvars, "src/db/db_sqlite3.c": DB_C}
    if stub:
        files["src/game/g_xp_saver_stub.c"] = (GUARDED_STUB if guarded else
                                               "void G_XPSaver_Load(gclient_t *cl) { }\n")
    return files


def build_files() -> dict[str, str]:
    return {"CMakeLists.txt": CMAKE,
            ".github/workflows/build-all.yml": BUILD_ALL,
            ".github/workflows/build-macos.yml": BUILD_MACOS,
            # Not a release workflow: must not add a leg.
            ".github/workflows/ci.yml": "cmake -B x -DFEATURE_LUA=ON\n"}


def statuses(stub: bool = True, build: dict[str, str] | None = None,
             guarded: bool = False, own_db: bool = False) -> dict[str, g.Release]:
    src = sources(stub, guarded, own_db)
    etl = g.extract_etl(src)
    ctx = g.build_context(build_files() if build is None else build, src)
    return {n: g.release_status(c, ctx) for n, c in etl.items()}


class GuardTests(unittest.TestCase):
    def test_nesting_and_else(self):
        lines = G_CVARS.split("\n")
        guards = g.preprocessor_guards(G_CVARS)
        at = {ln.split('"')[1]: guards[i] for i, ln in enumerate(lines) if '"' in ln}
        self.assertEqual(at["g_always"], ())
        self.assertEqual(at["lua_modules"], (("FEATURE_LUA", True),))
        self.assertEqual(at["g_allowBotSwap"], (("FEATURE_OMNIBOT", True), ("ETLEGACY_DEBUG", True)))
        self.assertEqual(at["g_nomultiview"], (("FEATURE_MULTIVIEW", False),))

    def test_unknown_if_expression_counts_as_built(self):
        guards = g.preprocessor_guards("#if X > 2\nrow\n#endif\n")
        self.assertEqual(guards[1], (("?", True),))


class LegTests(unittest.TestCase):
    def test_matrix_and_plain_legs(self):
        legs = g.release_legs(build_files())
        self.assertEqual([l for l, _ in legs], ["linux-i386", "linux-armv7", "linux-x86_64", "macos"])
        flags = dict(legs)
        self.assertEqual(flags["linux-armv7"]["FEATURE_OMNIBOT"], "OFF")
        self.assertEqual(flags["linux-i386"]["FEATURE_LUA"], "OFF")
        self.assertEqual(flags["macos"]["CMAKE_OSX_ARCHITECTURES"], "x86_64;arm64")


class StatusTests(unittest.TestCase):
    def test_statuses(self):
        r = statuses()
        self.assertEqual(r["g_always"].status, "yes")
        self.assertEqual(r["lua_modules"].status, "unavailable")       # -DFEATURE_LUA=OFF everywhere
        self.assertEqual(r["omnibot_path"].status, "partial")          # off on armv7 only
        self.assertEqual(r["omnibot_path"].missing_on, ["linux-armv7"])
        self.assertEqual(r["g_allowBotSwap"].status, "unavailable")    # debug-only macro
        self.assertEqual(r["g_multiview"].status, "yes")               # option default ON
        self.assertEqual(r["g_nomultiview"].status, "unavailable")     # #else branch
        self.assertEqual(r["g_synchronousClients"].status, "unavailable")  # never defined
        self.assertEqual(r["g_xpSaver"].status, "no_effect")           # stub file present
        self.assertEqual(r["db_mode"].status, "no_effect")             # FEATURE_DBMS off everywhere

    def test_stub_rule_follows_the_stub_file(self):
        self.assertEqual(statuses(stub=False)["g_xpSaver"].status, "yes")

    def test_dbms_on_somewhere_means_db_cvars_work(self):
        b = build_files()
        b[".github/workflows/build-macos.yml"] = BUILD_MACOS.replace("-DFEATURE_DBMS=OFF", "-DFEATURE_DBMS=ON")
        self.assertEqual(statuses(build=b)["db_mode"].status, "yes")

    def test_guarded_stub_follows_feature_dbms(self):
        # v0.15.0 layout: stub body under #ifndef FEATURE_DBMS. With DBMS
        # off on every leg it is still the stub that runs ...
        self.assertEqual(g.stub_guard(GUARDED_STUB), "FEATURE_DBMS")
        r = statuses(guarded=True)
        self.assertEqual(r["g_xpSaver"].status, "no_effect")
        self.assertIn("FEATURE_DBMS=OFF", r["g_xpSaver"].reason)
        # ... with DBMS on in a release leg the real saver is compiled.
        b = build_files()
        b[".github/workflows/build-macos.yml"] = BUILD_MACOS.replace("-DFEATURE_DBMS=OFF", "-DFEATURE_DBMS=ON")
        self.assertEqual(statuses(build=b, guarded=True)["g_xpSaver"].status, "yes")
        # An unguarded (pre-v0.15.0) stub keeps "no effect" even then.
        self.assertEqual(statuses(build=b)["g_xpSaver"].status, "no_effect")

    def test_own_database_keeps_db_cvars_without_effect(self):
        b = build_files()
        b[".github/workflows/build-macos.yml"] = BUILD_MACOS.replace("-DFEATURE_DBMS=OFF", "-DFEATURE_DBMS=ON")
        r = statuses(build=b, guarded=True, own_db=True)
        self.assertEqual(r["db_mode"].status, "no_effect")
        self.assertIn("vg_progressdb", r["db_mode"].reason)
        self.assertEqual(r["g_xpSaver"].status, "yes")

    def test_no_workflows_means_no_claims(self):
        r = statuses(build={"CMakeLists.txt": CMAKE})
        self.assertTrue(all(x.status == "yes" for x in r.values()))


class MarkTests(unittest.TestCase):
    def test_unmarked_and_stale_rows(self):
        src = sources()
        etl = g.extract_etl(src)
        rel = {n: g.release_status(c, g.build_context(build_files(), src)) for n, c in etl.items()}
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d)
            (docs / "book").mkdir()
            (docs / "book-de").mkdir()
            (docs / g.APPENDIX_C_EDITIONS["en"]).write_text(
                "| [[etl-cvar.lua_modules]]`lua_modules` | _(empty)_ | "
                "*Not available in {vg-name} release builds* (built without Lua). Lua.\n"
                "| [[etl-cvar.omnibot_path]]`omnibot_path` | `+x+` | Folder.\n"
                "| [[etl-cvar.g_always]]`g_always` | `+1+` | "
                "*No effect in {vg-name} release builds* oops.\n", encoding="utf-8")
            (docs / g.APPENDIX_C_EDITIONS["de"]).write_text(
                "| [[etl-cvar.lua_modules]]`lua_modules` | _(leer)_ | "
                "*In {vg-name}-Release-Builds nicht verfügbar* (ohne Lua gebaut).\n",
                encoding="utf-8")
            unmarked, stale = g.release_marks(etl, rel, docs)
        self.assertEqual(len(unmarked), 1)
        self.assertIn("omnibot_path", unmarked[0])
        self.assertIn("for linux-armv7", unmarked[0])
        self.assertEqual(len(stale), 1)
        self.assertIn("g_always", stale[0])


# Shaped like the game-mode and settings-table code of mod v0.18.0
# (bg_vg_gungame.h/.c, g_vg_mode.c, g_vg_mode_gungame.c). These
# registrations use macros and a table loop instead of string literals, and
# Appendix B silently missed all of them (vg_mode, vg_mode_gungame_*,
# vg_fun_hns_*, vg_fun_venom_*, vg_fun_tripmines_*) until the generator
# learned both forms. A regression would drop ~75 cvars again unnoticed.
MODE_H = """\
#define VG_MODE_CVAR "vg_mode"
#define VG_GG_CVAR_LADDER "vg_mode_gungame_ladder"
#define VG_GG_DEF_LADDER "mp40 knife"
typedef struct
{
	int        min;   /* layout on purpose not name-first */
	const char *cvar;
	const char *def;
	int        max;
} vg_gg_setting_def_t;
typedef struct { const char *cvar; int x; } other_t;
"""
MODE_BG = """\
/*
 * Every number of the mode as a cvar.
 * line two
 * line three
 * line four
 */
static const vg_gg_setting_def_t s_vg_gg_settings[2] =
{
	{ 1, "vg_mode_gungame_killsperstep", "1", 10 },
	{ 0, "vg_mode_gungame_rounds",       "1", 100 }
};
static const other_t s_other[1] = { { "vg_not_a_setting", 1 } };
"""
MODE_G = """\
static void reg(void)
{
	int i;
	vg_Fun_RegisterCvar(VG_MODE_CVAR, "", CVAR_ARCHIVE);
	for (i = 0; i < 2; i++)
	{
		const vg_gg_setting_def_t *d = vg_GG_Setting(i);

		vg_Fun_RegisterCvar(d->cvar, d->def, CVAR_ARCHIVE);
	}
	vg_Fun_RegisterCvar(VG_GG_CVAR_LADDER, VG_GG_DEF_LADDER, CVAR_ARCHIVE);
	vg_Fun_RegisterCvar(UNKNOWN_NAME_MACRO, "1", CVAR_ARCHIVE);
	/* vg_Fun_RegisterCvar(VG_MODE_CVAR, "commented", 0); */
}
"""


class ModeCvarTests(unittest.TestCase):
    def _cvars(self):
        cvars, _ = g.extract({"src/game/bg_vg_gungame.h": MODE_H,
                              "src/game/bg_vg_gungame.c": MODE_BG,
                              "src/game/g_vg_mode_gungame.c": MODE_G})
        return {c.name: c for c in cvars}

    def test_macro_registrations(self):
        c = self._cvars()
        self.assertEqual(c["vg_mode"].default, "")
        self.assertEqual(c["vg_mode"].kind, "fun")
        self.assertEqual(c["vg_mode_gungame_ladder"].default, "mp40 knife")
        # An unresolvable name macro is skipped, never listed by its macro.
        self.assertNotIn("UNKNOWN_NAME_MACRO", c)

    def test_settings_table_rows(self):
        c = self._cvars()
        k = c["vg_mode_gungame_killsperstep"]
        # Fields mapped through the typedef's member order, not position 0/1.
        self.assertEqual(k.default, "1")
        self.assertEqual(k.flags, ["CVAR_ARCHIVE"])
        self.assertEqual(k.kind, "fun")
        self.assertEqual(c["vg_mode_gungame_rounds"].default, "1")
        self.assertEqual(k.locations[0].path, "src/game/bg_vg_gungame.c")
        # Every row gets the comment above the table.
        self.assertIn("Every number of the mode", k.locations[0].comment)
        self.assertIn("Every number of the mode", c["vg_mode_gungame_rounds"].locations[0].comment)
        # A table of a struct no loop registers is not a cvar table.
        self.assertNotIn("vg_not_a_setting", c)

    def test_long_shared_comment_quoted_once(self):
        c = self._cvars()
        cvars = sorted(c.values(), key=lambda x: x.name)
        cov = {"page_files": {"cvar": {}, "cmd": {}}}
        doc = g.write_adoc(cvars, [], cov, "o/r", "v0.0.0", "", lang="en")
        self.assertEqual(doc.count("Every number of the mode"), 1)
        self.assertIn("Same source comment as `vg_mode_gungame_killsperstep` above.", doc)


# Shaped like the backlog batch 1 cases (mod v0.20.x). Each snippet is a
# form the generator once misread or missed; see the comments in
# gen_reference.py at RE_TRAP_REG, RE_CMD_ROW, RE_CONSOLE_FN and
# INTERNAL_NAMES for the why.

# bg_misc.c: a cvar -> serverinfo-flag table that looks like a command
# table, next to a real command table whose handler is a function. The
# K_F5 row is ui_shared.c's key-binding table (also not a command).
BG_MISC = """\
const voteType_t voteToggles[] =
{
	{ "vote_allow_map",     CV_SVF_MAP  },
	{ "vg_vote_allow_mode", CV_SVF_MODE }
};
static bind_t g_bindings[] =
{
	{ "vg_hidecam", K_F5, -1, K_F5, -1, -1, -1, -1 },
};
"""
G_SVCMDS = """\
static consoleCommandTable_t consoleCommandTable[] =
{
	{ "vg_status", Svcmd_VG_Status_f },
};
void Svcmd_VG_Status_f(void) { }
"""
# g_cmds_ext.c: the handler is the fifth field, the second a usage flag.
G_CMDS_EXT = """\
static const command_t aCommandInfo[] =
{
	{ "vg_link", CMD_USAGE_ANY_TIME, qtrue, qtrue, vg_Link_Cmd, " <code>:^7 Links you" },
};
"""
G_VG_LINK = "void vg_Link_Cmd(gentity_t *ent, unsigned int dwCommand, int value) { }\n"
# g_vg_admin.c: console commands compared by name in a dispatcher, plus
# one in a comment (must not count) and a client-side twin in cgame
# (must not count: CG_ConsoleCommand is the client's console).
G_VG_ADMIN = """\
qboolean vg_Admin_ConsoleCommand(const char *cmd)
{
	char line[256];

	/* "}" in a comment must not end the body: Q_stricmp(cmd, "vg_ghost") */
	if (cmd[0] == '!') { G_Printf("}"); }
	else if (!Q_stricmp(cmd, "vg_adm")) { }
	else if (!Q_stricmp(cmd, "vg_admin_setlevel")) { }
	return qfalse;
}
void vg_Other(const char *cmd) { if (!Q_stricmp(cmd, "vg_not_console")) { } }
"""
CG_CMDS = 'qboolean CG_ConsoleCommand(const char *cmd) { if (!Q_stricmp(cmd, "vg_client_only")) { } }\n'
# A default printed with va() from an integer macro (or a literal), and an
# internal state cvar (INTERNAL_NAMES: vg_kniferound_state, CVAR_ROM).
VA_INT = """\
#define VG_EXAMPLE_INTERVAL_DEFAULT  300
	trap_Cvar_Register(&s_ex.interval, "vg_example_interval", va("%d", VG_EXAMPLE_INTERVAL_DEFAULT),
	                   CVAR_ARCHIVE);
	trap_Cvar_Register(&s_ex.lit, "vg_lit_interval", va("%i", 60), CVAR_ARCHIVE);
	trap_Cvar_Register(NULL, "vg_kniferound_state", "", CVAR_ROM);
"""


class BacklogBatch1Tests(unittest.TestCase):
    def _extract(self):
        cvars, cmds = g.extract({"src/game/bg_misc.c": BG_MISC,
                                 "src/game/g_svcmds.c": G_SVCMDS,
                                 "src/game/g_cmds_ext.c": G_CMDS_EXT,
                                 "src/game/g_vg_link.c": G_VG_LINK,
                                 "src/game/g_vg_admin.c": G_VG_ADMIN,
                                 "src/cgame/cg_consolecmds.c": CG_CMDS,
                                 "src/game/g_vg_example.c": VA_INT})
        return {c.name: c for c in cvars}, {c.name: c for c in cmds}

    def test_lookup_tables_are_not_commands(self):
        # vg_vote_allow_mode is a cvar name in a cvar -> flag table, and
        # vg_hidecam's K_F5 row is a key binding: no function, no command.
        _, cmds = self._extract()
        self.assertNotIn("vg_vote_allow_mode", cmds)
        self.assertEqual(cmds.get("vg_hidecam"), None)
        self.assertEqual(cmds["vg_status"].handler, "Svcmd_VG_Status_f")

    def test_handler_is_the_first_function_field(self):
        _, cmds = self._extract()
        self.assertEqual(cmds["vg_link"].handler, "vg_Link_Cmd")

    def test_console_dispatcher_names(self):
        _, cmds = self._extract()
        for name in ("vg_adm", "vg_admin_setlevel"):
            self.assertEqual(cmds[name].handler, "vg_Admin_ConsoleCommand")
            self.assertEqual(cmds[name].kind, "server console / rcon")
        # Commented out, outside a *ConsoleCommand function, or cgame.
        for name in ("vg_ghost", "vg_not_console", "vg_client_only"):
            self.assertNotIn(name, cmds)

    def test_va_integer_default(self):
        cvars, _ = self._extract()
        self.assertEqual(cvars["vg_example_interval"].default, "300")
        self.assertEqual(cvars["vg_example_interval"].flags, ["CVAR_ARCHIVE"])
        self.assertEqual(cvars["vg_lit_interval"].default, "60")

    def test_internal_names(self):
        # Every entry carries a reason, and the list only holds names the
        # generator would otherwise keep (vanguard names).
        for name, why in g.INTERNAL_NAMES.items():
            self.assertTrue(why.strip(), name)
            self.assertTrue(g.is_vanguard_name(name), name)
        cvars, cmds = self._extract()
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d)
            (docs / "cvar").mkdir()
            (docs / "cmd").mkdir()
            (docs / "cvar" / "vg_example_interval.adoc").write_text(
                "[[cvar.vg_example_interval,`vg_example_interval`]]\n", encoding="utf-8")
            cov = g.coverage(list(cvars.values()), list(cmds.values()), docs)
            # Internal state is not "without a page"; real gaps still are.
            self.assertNotIn("vg_kniferound_state", cov["cvars_without_page"])
            self.assertIn("vg_kniferound_state", cov["internal"])
            self.assertIn("vg_lit_interval", cov["cvars_without_page"])
            self.assertEqual(cov["internal_with_page"], [])
            # A page for an internal name is reported.
            (docs / "cvar" / "vg_kniferound_state.adoc").write_text(
                "[[cvar.vg_kniferound_state,`vg_kniferound_state`]]\n", encoding="utf-8")
            cov = g.coverage(list(cvars.values()), list(cmds.values()), docs)
            self.assertEqual(cov["internal_with_page"], ["vg_kniferound_state"])
        doc = g.write_adoc(sorted(cvars.values(), key=lambda c: c.name), [],
                           {"page_files": {"cvar": {}, "cmd": {}}}, "o/r", "v0.0.0", "", lang="de")
        self.assertIn("| `vg_kniferound_state` | _(empty)_ | `CVAR_ROM` | qagame (Server) | _intern_", doc)


if __name__ == "__main__":
    unittest.main()
