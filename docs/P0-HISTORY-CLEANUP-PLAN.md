# P0 · 公开Git历史清理方案（待执行确认）

本文件是可执行方案和已验证的本地试运行记录，不代表远端历史已重写。当前线上入口1449.wuyong.win；P1修订与P0不可逆操作分开处理。任何备份、blob清单与清理候选均在仓库外交接目录，不上传公开仓库。

## 已核对的范围

2026-12-02，基线1927055：仓库se7enlele/beijing-defense-1449为公开fork，父仓库atbfun/kingdomrush，约90MB，无子fork、PR、标签、release、issue、star或watcher。远端4条分支为main、codex/history-review、feat/beijing-1449、feat/replace-assets。main无分支保护。Actions只有一个仍有效的产物，属于已替换CC0版，无需为本次清理删掉它。

按已盘点旧媒体的SHA-256对可达Git blob逐个读取、哈希，发现9,424个旧媒体blob；当前main树命中0。另清除历史中的kingdomrush/assets/、kingdomrush/analysis/及web/assets下旧audio.json、game-data.json、sprites.json。只按路径删除同名图片会误删后来的新地图和CC0替换图，本方案按旧媒体内容识别，保留当前新素材。

仓库外已制作并验证完整before-cleanup.bundle；原工作区、用户未跟踪原画及评估文件未改动。对仅含远端4分支的裸克隆试清理后：可达旧媒体命中0，main树对象与清理前完全一致。候选没有origin，不能误向远端推送。试运行没有重写主工作区或公开仓库。

## 为什么不能只force push main

- 另外3条分支也指向旧历史，必须一并清理。
- 此仓库仍在原游戏仓库的fork网络内。GitHub说明，重写历史并不清除其他fork、他人克隆、PR引用或所有缓存；不能把本仓库强推等同于全网擦除。
- GitHub现提供Leave fork network功能：公开、小于1GB且无子fork的仓库符合文档列出的条件。该操作永久不可重新连接原网络，仓库关联元数据可能丢失；还需核对Cloudflare GitHub App的连接是否仍有效。即使本仓库现在无PR/issue，仍须单独确认这个新影响。

依据：[移除历史数据的限制](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)、[脱离fork网络](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/detaching-a-fork)。这里借鉴技术清理方法，没有把商业美术误称为凭据或承诺GitHub按敏感数据流程清除非敏感内容。

## 建议执行顺序

1. 用户明确确认“现在脱离fork网络并重写这4条分支历史”，接受提交SHA变化、可能的元数据丢失和Cloudflare连接复查。若不接受，则P0保持未关闭，不能写成已彻底清理。
2. 暂停其他助手和开发者向旧历史提交。固定实际远端4个SHA；保存离线完整备份、有效CC0部署和发布文件哈希。执行前将候选刷新到实际批准的最终main，不丢P1新修订。
3. 在GitHub Settings → General → Danger Zone完成Leave fork network，再核实fork=false及仓库名、ID、权限和GitHub App连接。若功能不可用或影响与文档不符，停下，不擅自删仓库重建。
4. 在仓库外候选中用git-filter-repo 2.47.0以上按旧blob ID移除媒体，并剔除上述旧副本/反编译/JSON路径。逐分支记录旧新SHA；主树、42媒体、三图与data.js必须完全一致。完整历史blob扫描命中0；导出快照运行全部单测与网页检查。
5. 强推前再次读取远端4个SHA，任一改变即停下刷新方案；对每个确定的分支使用带确切旧SHA的force-with-lease，不用push --mirror，也不推本机refs/codex或旧备份。所有4条分支都必须更新，不能仅推main便宣告完成。
6. 新克隆远端，复扫所有公开分支/标签，确认main树不变、旧媒体0命中。旧本机Git元数据只留离线备份；后续从清理后的新克隆开发，不能git pull旧克隆后再push，以免污染回流。保留用户未跟踪文件时仅迁移其普通文件，不迁移旧.git或分支引用。
7. 观察Cloudflare生产部署对应新main SHA、23项原有测试及后续新增测试全过，正式域名与三关复验。若GitHub App因脱离fork失联，重新连接同一已清理仓库；保持现有Cloudflare成功部署继续提供服务，不自动更换域名、不恢复旧GitHub工作流。

## 验收和边界

P0可关闭的本方范围：脱离fork网络；本仓库全部公开refs的新克隆可达旧媒体为0；当前发布树和三张新图不变；Cloudflare重新实证自动发布；其他助手获得重新克隆说明。GitHub缓存、父仓库和他人克隆不在本方可擦除范围，不能承诺其全部消失。

禁止用撤销整个素材替换合并提交的方式回滚。清理过程中如需恢复网站，仅使用已核验CC0成功部署；不能把含旧素材的bundle重新推回公开仓库。历史备份仅供离线取证或修复，不是公开回滚包。
