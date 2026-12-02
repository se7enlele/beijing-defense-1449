# 1449 北京保卫战 · Cloudflare Pages 部署

正式地址：https://1449.wuyong.win/ 。备用平台地址：https://beijing-defense-1449.pages.dev/ 。

代码仓库：`se7enlele/beijing-defense-1449`，生产分支 `main`。Cloudflare Pages 项目实际名为 `beijing-defense-1449`；最初计划的 `kingdomrush-1449` 未采用，不要向不存在的同名项目或域名配置发布。

## 构建配置

|配置|值|
|---|---|
|Git 集成|Cloudflare GitHub App 连接上述仓库|
|生产分支|main|
|Framework preset|None|
|Root directory|仓库根目录，保持默认|
|Build command|`node --test kingdomrush/tests/*.test.cjs`|
|Build output directory|`kingdomrush/web`|
|环境变量|`NODE_VERSION=22`|

2026-12-02已从Cloudflare首次部署日志核实：克隆提交c4fe600，Node22.23.4执行上述命令，23项测试全过，然后上传53个文件。无需npm安装或前端打包；不填写Workers的`npx wrangler deploy`。

之后推送main，由Git集成自动开始生产构建；测试命令退出非零时不应发布该次构建。每次在Cloudflare Deployments及GitHub的Cloudflare Pages检查中核对同一提交SHA和成功状态，不能把手动重试当成自动触发证明。仓库外的验收记录保存具体部署ID、SHA及时间。

## 发布目录和资源边界

唯一输出源是`kingdomrush/web/`实体目录。目录跟踪文件共53项：运行HTML/CSS/JS、42个媒体以及provenance.json；无原画、交接包、测试脚本或.bak。Cloudflare按输出目录原样发布，不继承旧rsync的排除规则。提交前检查：

```powershell
git ls-files 'kingdomrush/web/**/*.bak'
node --test kingdomrush/tests/*.test.cjs
```

第一条应无输出。有已跟踪备份时先移出发布目录、git rm并提交，再部署。不要用旧的kingdomrush/assets覆盖web/assets，不重新生成data.js，前台RELEASE_STAGE_COUNT=3保持不变。三张2347/2344/2341 PNG仍为800×600，哈希和来源见web/assets/provenance.json及ASSET-PROVENANCE.md。

## 域名与旧部署

自定义域名为1449.wuyong.win，对应Pages项目beijing-defense-1449；DNS目标为beijing-defense-1449.pages.dev，由Cloudflare代理并签发HTTPS证书。2026-12-02已在默认TLS校验开启时验证正式域名HTTP200，并完成游戏验收。

旧GitHub工作流Deploy to GitHub Pages（ID436650665）已先禁用，再在提交ea37f49中删除.github/workflows/deploy-pages.yml。后续不再同时向GitHub Pages发布。旧站可能保留旧快照，不作为正式入口；不要为回滚而直接恢复旧自动工作流。

## 验收与故障处理

两种地址均需检查：三关名称与卡片、三张地图200及哈希、当前与旧存档进度/3、造塔升级出售、英雄与两技能、下一波、暂停、速度、静音和音频、三关题库奖励/错题本/15秒封锁/去重、4秒快讯、三条复盘与答对计数、第三关回地图和拒绝第四关、桌面及390px无横向溢出、Console无相关异常。

2026-12-02正式域名已真实打通三关6/8/10波，共击败755名敌人；每关答对1题后的结算计数正确。完整媒体校验使用浏览器实际fetch链路，42项哈希一致；早期独立API下载超时不能混写成文件缺失。截图和JSON在本机仓库外交接目录。

部署或验收失败时先记录失败SHA和日志，不自动改代码反复重推。可在用户授权后使用Cloudflare已成功的部署恢复服务，或git revert本次问题提交再推main，让同一测试门禁重新构建。不要回滚到含旧商业媒体的早期树。现有static-site.zip继续保留，发布前核对其对应提交及素材范围；.bak和原画不上传。

**禁止撤销整个素材替换合并提交来回滚。** 那会把旧提取媒体重新带回源码和线上。只能使用已核验的CC0版部署，或回退CC0基线之后的具体应用改动。Git历史清理另见P0方案，未执行前不得声称旧历史已经删除；清理后其他助手必须从新历史重新克隆，不得把旧bundle或旧分支推回远端。
