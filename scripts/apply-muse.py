#!/usr/bin/env python3
"""Generate custom/ACL4SSR_Online_Full_AdblockPlus.ini from the synced main config.

The main config (ACL4SSR-youshandefeiyang/ACL4SSR_Online_Full_AdblockPlus.ini)
is synced verbatim from upstream. This script re-applies the user's own
Muse additions on top of it, so the custom copy always follows upstream
updates while keeping the Muse group and rules.

Muse additions:
  - 1 ruleset line pointing at the Loon Muse rule list
    (juner922/muse-loon-rules, MuseAI.list), inserted after the last
    Ai-platform ruleset line. The list covers the previous 11 inline
    domains plus 13 more (VM infra, WhatsApp, extra Meta infra).
  - 1 custom_proxy_group line (select), inserted after the Ai-platform group.

Idempotent: any existing Muse lines are stripped first, so running the
script twice produces the same output. Fails loudly if the Ai-platform
anchor lines are missing (upstream restructured the file).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "ACL4SSR-youshandefeiyang" / "ACL4SSR_Online_Full_AdblockPlus.ini"
DST = ROOT / "custom" / "ACL4SSR_Online_Full_AdblockPlus.ini"

MUSE_RULESET_URL = (
    "https://raw.githubusercontent.com/juner922/muse-loon-rules/main/MuseAI.list"
)
MUSE_GROUP = (
    "custom_proxy_group=Ⓜ️ Muse`select`[]🚀 节点选择`[]♻️ 自动选择`[]🔯 故障转移"
    "`[]🇸🇬 狮城节点`[]🇭🇰 香港节点`[]🇨🇳 台湾节点`[]🇯🇵 日本节点`[]🇺🇲 美国节点"
    "`[]🇰🇷 韩国节点`[]🚀 手动切换`[]DIRECT"
)


def main() -> int:
    lines = SRC.read_text(encoding="utf-8").splitlines()
    # Strip any existing Muse lines (idempotent).
    lines = [l for l in lines
             if not l.startswith("ruleset=Ⓜ️ Muse,")
             and not l.startswith("custom_proxy_group=Ⓜ️ Muse")]

    # Anchor 1: last Ai-platform ruleset line.
    ai_rule_idx = [i for i, l in enumerate(lines)
                   if l.startswith("ruleset=💬 Ai平台,")]
    if not ai_rule_idx:
        print("ERROR: no 'ruleset=💬 Ai平台' anchor in main config", file=sys.stderr)
        return 1
    insert_at = ai_rule_idx[-1] + 1
    lines.insert(insert_at, f"ruleset=Ⓜ️ Muse,{MUSE_RULESET_URL}")

    # Anchor 2: Ai-platform proxy group line.
    ai_group_idx = [i for i, l in enumerate(lines)
                    if l.startswith("custom_proxy_group=💬 Ai平台")]
    if not ai_group_idx:
        print("ERROR: no 'custom_proxy_group=💬 Ai平台' anchor in main config",
              file=sys.stderr)
        return 1
    lines.insert(ai_group_idx[0] + 1, MUSE_GROUP)

    DST.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {DST} ({len(lines)} lines, Muse ruleset URL + 1 group)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
