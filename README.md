# 1449 北京保卫战 · 三关首发版

原生 JavaScript / Canvas 历史教学塔防。三关：德胜门外、西直门外、彰义门决战。前台固定三关；没有账户、数据库或前端构建依赖。

## 本地游玩

```powershell
python kingdomrush/serve.py
# http://127.0.0.1:18868/
node --test kingdomrush/tests/*.test.cjs
```

H 移动于谦；Q 神机齐射；E 勤王义军；N 下一波；P/空格暂停；1–4 建塔；Esc 取消。冷却中的技能可以答历史题充能：答对立即就绪并获得40金币，答错存入错题本，同一技能15秒内不能再次答题。胜利后有本关复盘。

## 静态素材替换阶段

本分支使用已核验CC0的Kenney建筑/音效组件和OpenGameArt音乐，人物、明式屋顶与拒马由可复现绘图代码补画，无图像生成服务。每个角色只有一个静态帧，动画留待第二阶段。三张用户新地图原样保留。

- [完整来源和许可](docs/ASSET-PROVENANCE.md)
- [静态图预览](docs/static-sprites-preview.png)
- [部署说明](docs/DEPLOYMENT.md)
- [独立历史审校记录](docs/HISTORY-REVIEW.md)；题库修订与素材替换保留各自独立提交。

核心战斗参数、路径和波数保持不变。底层15关机械数据保留以兼容原有规则测试；前台仍只允许3关。其他关卡的旧提取媒体、原始资源目录及反编译材料已从当前分支树移除。旧Git提交历史仍含原文件，普通删除不代表历史已被抹除。

## 复现新素材

安装Python Pillow，并提供本地FFmpeg：

```powershell
$env:FFMPEG='C:\tools\ffmpeg.exe'
python tools/build_assets.py
```

生成器只读取 `art-source/` 中的已许可输入及自绘几何，不读取旧提取素材，也不重新生成 `data.js`。生成30个静态精灵、9段声音及来源清单。准备/战斗音乐使用完整CC0曲目；胜利提示是CC0短乐句，不将短乐句循环冒充背景音乐。音乐不是明代器乐复原。

## 发布边界

正式地址为 https://1449.wuyong.win/ ，由 Cloudflare Pages 连接 `se7enlele/beijing-defense-1449` 的 main 分支自动测试并发布；备用地址为 https://beijing-defense-1449.pages.dev/ 。旧 GitHub Pages 工作流已停用并删除，配置见部署说明。原目录名及内部兼容标识保留，旧 Git 历史未重写。
