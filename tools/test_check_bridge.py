#!/usr/bin/env python3
"""Self-tests for tools/check_bridge.py.

Run with:  python -B tools/test_check_bridge.py
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import check_bridge  # noqa: E402

C_SAMPLE = """
int f(Db *d, const Charac *c, Err err) {
    OnlineCommand req;
    return online_submit(d,c,amount,NULL,add?"add_coin":"set_coin",1,&req,err)
        && online_submit(d,c,value,extra,"set_money",2,&req,err);
}
"""

LUA_SAMPLE = """
        local queues = {
            {version=1, suffix='v1', field='coin', operations="'set_coin','add_coin'"},
            {version=2, suffix='v2', field='money', operations="'set_money'"},
        }
"""

UI_SAMPLE = """
static int gm_bridge_version(int id) {
    switch(id) {
        case A:return 1;
        case B:return 2;
        default:return 0;
    }
}
"""

README_SAMPLE = "版本 v1 与 v2。"


class RegistryTests(unittest.TestCase):
    def test_c_registry_collects_both_ternary_operations(self):
        registry = check_bridge.c_registry(C_SAMPLE)
        self.assertEqual(registry[1], {"add_coin", "set_coin"})
        self.assertEqual(registry[2], {"set_money"})

    def test_lua_registry_reads_versions_and_operations(self):
        registry = check_bridge.lua_registry(LUA_SAMPLE)
        self.assertEqual(registry[1], {"set_coin", "add_coin"})
        self.assertEqual(registry[2], {"set_money"})

    def test_compare_accepts_consistent_registries(self):
        errors, warnings = check_bridge.compare(
            check_bridge.c_registry(C_SAMPLE),
            check_bridge.lua_registry(LUA_SAMPLE),
            {2},
            check_bridge.ui_versions(UI_SAMPLE),
            check_bridge.readme_versions(README_SAMPLE + " v2"),
        )
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_compare_reports_operation_missing_from_lua(self):
        errors, _ = check_bridge.compare(
            {1: {"set_coin", "add_coin", "inspect"}}, {1: {"set_coin"}}, {1}, {1}, {1}
        )
        self.assertTrue(any("'add_coin'" in e for e in errors))
        self.assertTrue(any("'inspect'" in e for e in errors))

    def test_compare_reports_lua_version_without_c_use(self):
        errors, _ = check_bridge.compare({1: {"a"}}, {1: {"a"}, 2: {"b"}}, {1}, {1}, {1})
        self.assertTrue(any("v2" in e for e in errors))

    def test_compare_reports_stale_version_bound(self):
        errors, _ = check_bridge.compare({1: {"a"}}, {1: {"a"}}, {1, 2}, {1}, {1})
        self.assertTrue(any("bound" in e for e in errors))

    def test_compare_warns_about_ui_and_readme_gaps(self):
        _, warnings = check_bridge.compare({1: {"a"}}, {1: {"a"}}, {1}, set(), set())
        self.assertEqual(len(warnings), 2)


class RepositoryTests(unittest.TestCase):
    """The real repository must stay parseable and internally consistent."""

    def test_repository_registries_agree(self):
        db_text = check_bridge.DB_ONLINE.read_text(encoding="utf-8")
        lua_text = check_bridge.LUA_BRIDGE.read_text(encoding="utf-8")
        c = check_bridge.c_registry(db_text)
        lua = check_bridge.lua_registry(lua_text)
        self.assertEqual(
            check_bridge.bridge_version_max(
                check_bridge.BRIDGE_PROTO.read_text(encoding="utf-8")),
            max(lua),
            "BRIDGE_VERSION_MAX must equal the highest gm_bridge.lua version",
        )
        self.assertGreaterEqual(len(lua), 11)
        errors, _ = check_bridge.compare(
            c,
            lua,
            check_bridge.effective_bounds(
                db_text, check_bridge.BRIDGE_PROTO.read_text(encoding="utf-8")),
            check_bridge.ui_versions(check_bridge.UI_CHAR.read_text(encoding="utf-8")),
            check_bridge.readme_versions(check_bridge.README.read_text(encoding="utf-8")),
        )
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
