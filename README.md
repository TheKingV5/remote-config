# remote-config

sub-web 前端（https://sub.369527.xyz）里远程配置的复刻仓库。

- 62 个远程配置文件，按来源分目录存放，见 [SOURCES.md](SOURCES.md)。
- GitHub Action 每天自动从上游同步，内容变化时自动提交。
- 另有 26 个前端条目因上游已失效（仓库/gist 删除、主机无法连接）未收录，前端里仍指向原始地址；同步脚本每天仍会尝试拉取，上游恢复后自动收录。

## 使用

前端（sub-web）里的远程配置地址指向本仓库，例如：

```
https://raw.githubusercontent.com/TheKingV5/remote-config/main/ACL4SSR/ACL4SSR_Online_Full.ini
```

## 同步

- 自动：`.github/workflows/sync.yml`，每天 03:00 UTC 运行，也可手动触发。
- 手动：`bash scripts/sync.sh`，再自行提交。
