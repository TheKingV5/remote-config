# 自定义配置

这个目录放你自己改过的远程配置文件。

- 每天凌晨 03:00 UTC 的自动同步只更新 `sync-manifest.tsv` 里列出的上游文件。
- `ACL4SSR_Online_Full_AdblockPlus.ini` 是**自动生成的**：每次同步后，`scripts/apply-muse.py` 会拿主配置（已同步到最新上游）重新加上 Muse 分组和 1 条规则集链接（指向 juner922/muse-loon-rules 的 MuseAI.list，24 个域名）。不要直接改这个文件，改了也会在下次同步时被覆盖；要改 Muse 的内容就改 `scripts/apply-muse.py`。
- 其他文件不会被自动同步碰到。你可以把某个上游配置复制进来自己改，或者直接放全新的 `.ini` / `.yml` 文件。
- 改好之后，在 sub-web 前端（`Subconverter.vue`）的远程配置列表里加一条，地址写成：
  `https://raw.githubusercontent.com/TheKingV5/remote-config/main/custom/<文件名>`
- 记得重建 sub-web 前端容器让新地址生效。
