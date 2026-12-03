# 自定义配置（不会被自动同步覆盖）

这个目录放你自己改过的远程配置文件。

- 每天凌晨 03:00 UTC 的自动同步只更新 `sync-manifest.tsv` 里列出的上游文件，**不会碰这个目录**。
- 你可以把某个上游配置复制进来自己改，或者直接放全新的 `.ini` / `.yml` 文件。
- 改好之后，在 sub-web 前端（`Subconverter.vue`）的远程配置列表里加一条，地址写成：
  `https://raw.githubusercontent.com/TheKingV5/remote-config/main/custom/<文件名>`
- 记得重建 sub-web 前端容器让新地址生效。
