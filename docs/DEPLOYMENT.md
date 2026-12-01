# 三关首发版部署说明

## 2026-12-01 CC0版发布更新（优先于下方早期记录）

用户已确认本地素材验收通过，授权整合独立史实修订、将仓库改名为 `se7enlele/beijing-defense-1449` 并合main部署。目标地址：https://se7enlele.github.io/beijing-defense-1449/ 。实际发布状态以Actions和线上验收为准；改名前API已确认Pages启用且 `build_type=workflow`。

唯一发布源仍是 `kingdomrush/web/`。旧 `kingdomrush/assets/` 和反编译材料已从当前树移除，不能再引用下方“留作原始副本”的早期方案。原图和备份在仓库外交接目录，.bak不部署。三张800×600新地图保留，其余媒体来源与哈希见ASSET-PROVENANCE.md和web/assets/provenance.json。旧Git历史未重写。

整合后23项测试（原17项、4项媒体约束、2项历史内容校验）。tests/browser.cjs已改成正常经济和伤害下真实三关6/8/10波实战；旧15关浏览器脚本及受控胜利专项不再代表本次证据。历史审校单独提交，见HISTORY-REVIEW.md。前台三关上限与data.js不变。

线上按交接文档第8节验证。可设置BASE_URL为正式地址重跑tests/browser.cjs，PLAYWRIGHT_MODULE/CHROME_PATH为本机工具路径，OUT_DIR为仓库外证据目录。另验每关题库、奖励/封锁/去重、音频、旧存档、4秒快讯及移动屏幕。

工作流仍为push main/workflow_dispatch → Node22测试 → rsync复制web排除*.bak → 上传github-pages → deploy-pages。改名后更新origin；不上传原画、art-source或交接包到网页目录。

回滚：保留旧static-site.zip作证据及应急包，但旧包含旧媒体，不能当作CC0版公开许可证明。失败时先汇报；经用户指示可git revert -m 1 <本次main合并SHA>并推main触发重部署，注意将恢复旧媒体。不自动回滚、不强推、不重写历史。新的CC0静态包另存仓库外交接目录。

以下为早期三关版准备记录；其中未启用Pages、旧17项测试和待审阅状态均已被上述更新取代。

## 正式资源与构建

- 发布范围：1449 北京保卫战 · 三关首发版；`RELEASE_STAGE_COUNT=3`，历史内容索引为 0、1、2。
- 唯一发布源：`kingdomrush/web/`，其 `assets/` 是 Git 跟踪的实体目录，不是指向 `../assets` 的软链接。
- `kingdomrush/assets/` 仅留作原始副本，不参与本地网页资源或 CI 构建；不要复制它覆盖 `web/assets/`。
- 三张正式 PNG（2347、2344、2341）均为 800×600。不要重新生成 data.js，覆盖其中历史改名与带版本的地图引用。
- `.bak` 保留在本地；`.gitignore` 排除资源备份，构建通过 rsync 再次排除所有 `*.bak`。
- 不需要 npm 安装或前端打包。Pages 产物根目录为 `_site`，包含 `index.html`、运行脚本及真实 `assets/`。

## 工作流

`.github/workflows/deploy-pages.yml` 保持 push main / workflow_dispatch 触发条件及原权限。

1. Checkout；Node 22 运行 `node --test kingdomrush/tests/*.test.cjs`。
2. 配置 Pages；确认 `web/assets` 是目录且不是软链接。
3. `rsync -a --exclude='*.bak' kingdomrush/web/ _site/`，创建 `_site/.nojekyll`。
4. 上传 `_site`，由 GitHub Pages 部署。

2026-12-01 本次核对：origin 为 se7enlele/kingdomrush；仓库 API 返回 `has_pages=false`，Pages API 返回 404。因此该仓库尚未启用 Pages，不能将 Source 已是 GitHub Actions 当成已完成事项。本次没有修改远端配置、推送、合并 main 或触发部署。

待项目方确认上线后，先在仓库 Settings → Pages 启用 GitHub Actions 作为 Source，再通过确认后的 main 合并/推送触发。若设置或权限变化，以届时实际查询为准。

## 本地验收

```powershell
python kingdomrush/serve.py
# http://127.0.0.1:18868/
node --test kingdomrush/tests/*.test.cjs
```

本次使用已在运行的 serve.py 服务，重新验证：
- 原有 17 项测试全通过；三张 HTTP 图片均为 800×600，内容哈希与交接发布清单一致。
- 选关仅 3 关，当前关卡及完成进度分母为 3，隐藏关卡的旧存档不计入当前进度。
- 建造、升级、出售、英雄移动、两技能道路释放、召唤、暂停/恢复、倍速、静音与手势解锁音频正常。
- 答题暂停冻结、答对 +40/立即充能/恢复、答错不扣生命/冷却不变/写入错题本、独立技能 15 秒封锁及解除均通过。
- 波次快讯、三关复盘、第三关终局返回选关、第 4 关 loadLevel 入口拒绝、390px 窄屏无溢出均通过；无页面运行错误。
- 胜利复盘专项使用受控终局状态触发真实引擎胜利事件，不代表第 2、3 关完整战斗平衡已人工通关。

原 `tests/browser.cjs` 仍含旧 15 关循环，不能把其旧报告当作三关版验收证据。完整交接与本次截图、专项脚本在本机 `E:/kingdomrush-handoff/20261201-three-stage/`，不属于公开发布内容。

## 发布边界

本次提交仅准备发布源与流水线，停留于 feat/beijing-1449。合并 main 会公开上线，必须等待项目方确认；素材发布范围由项目方另行确认。没有增加开放关卡、第三方服务或公开原画/备份的步骤。


## 静态CC0分支（待发布）

feat/replace-assets保留web/assets单一资源源，媒体已替换为CC0/项目绘图，旧副本和反编译材料不再分发。授权见ASSET-PROVENANCE.md；浏览器测试以三关完整战斗流程为准，不再使用旧15关截图报告。仓库改名建议beijing-defense-1449，因影响线上Pages URL，留待发布确认时操作。不得在审阅前合main或触发部署。
