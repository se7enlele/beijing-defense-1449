# 素材来源与替换范围

## CC0与原创边界

本分支清除的是当前Git树中旧SWF提取美术、声音、反编译AS及其重复文件，不对Git历史已删除作虚假声明。原15关路径/数值的兼容数据仍在data.js，按用户要求未重新生成。

三张新地图按用户指示保留，未被重新标记为CC0；其SHA-256在web/assets/provenance.json。其他39个运行媒体槽位使用下列CC0输入或本项目绘图来源。

## 来源证据

- Kenney Tower Defense Kit 2.1：https://kenney.nl/assets/tower-defense-kit ；包内授权原文：licenses/kenney-tower-defense-kit.txt。使用4个已许可预览组件（底座、木架、火炮、弩炮），不使用UFO、魔法水晶或Kenney标识。
- Kenney RPG Audio：https://kenney.nl/assets/rpg-audio ；原文：licenses/kenney-rpg-audio.txt。
- Kenney Impact Sounds：https://kenney.nl/assets/impact-sounds ；原文：licenses/kenney-impact-sounds.txt。
- Kenney Music Jingles：https://kenney.nl/assets/music-jingles ；原文：licenses/kenney-music-jingles.txt。仅用于胜利提示。
- RandomMind / Exploration：https://opengameart.org/content/medieval-exploration ；作者页面CC0声明、原始文件与页面哈希见licenses/oga-exploration.md。完整曲目用作准备BGM。
- skrjablin / The Final Battle：https://opengameart.org/content/the-final-battle ；CC0来源记录见licenses/oga-battle.md。完整曲目用作战斗BGM，不声称是明朝音乐。
- 人物、旗帜、明式屋顶、拒马：tools/build_assets.py的确定性几何绘制；CC0声明见licenses/project-drawings-CC0.txt。不调用图像生成模型，不以原图描摹/滤镜冒充新素材。

art-source/sources.json记录逐个输入文件的许可和SHA-256；web/assets/provenance.json记录每个输出、原始输入及处理方式。完整官方下载压缩包及网站授权证据另存于本机交接目录，未打包无关素材。

## 输出映射

30个静态精灵沿用原文件名。20个塔和建造点保留原单帧尺寸；9个人物图改为64×80，sprites.js中的width/height/frames=1、drawWidth/drawHeight和anchorX/Y同步更新，renderer.js按新元数据绘制。脚底居中，不再把新图误当12帧图集。

英雄改为官袍、乌纱帽、卷册；明军使用红衣、甲胄和长枪；瓦剌分轻步兵、甲兵、轻骑、重骑、持盾亲兵；不再使用狼或奇幻不朽者外观。旧内部枚举保留兼容，不作为界面名展示。八个专精的建筑和界面名也换成明军武器/营阵名目，其战斗数值和简化机制不变。

投射物原本为Canvas程序绘制；现将光球/陨火外观调整为铁蒺藜与炮弹烟迹，模拟命中和伤害规则不动。

| 原声音ID | 同名输出 | 新输入 |
| --- | --- | --- |
| Sound_GUIButtonCommon | audio/143.m4a | art-source/kenney-rpg-audio/metalClick.ogg |
| Sound_Reinforcements1 | audio/110.m4a | art-source/kenney-rpg-audio/cloth1.ogg |
| hero_dragon_fireball_explode | audio/254.m4a | art-source/kenney-impact-sounds/impactMetal_heavy_000.ogg |
| Sound_TowerArcherTaunt1 | audio/80.m4a | art-source/kenney-impact-sounds/impactMetal_medium_000.ogg |
| archmage_attack | audio/385.m4a | art-source/kenney-rpg-audio/knifeSlice.ogg |
| Sound_ArrowRelease2 | audio/172.m4a | art-source/kenney-impact-sounds/impactMetal_light_000.ogg |
| music_Desert_Prep | audio/212.mp3 | art-source/oga-music/exploration.mp3 |
| music_Desert_Battle | audio/213.mp3 | art-source/oga-music/battle.ogg |
| music_Victory_Theme | audio/202.mp3 | art-source/kenney-music-jingles/jingles_PIZZI00.ogg |

6个音效保留m4a文件名，准备/战斗/胜利保留mp3文件名；使用FFmpeg重新编码、响度或采样调整，转换参数在来源清单中。三张地图及教学逻辑不改。

## 旧文件逐项核对

docs/asset-cleanup-receipt.csv逐行对应盘点的10,040个文件：保留3张新图；替换39个运行媒体；移除9,992个未用媒体和3个JSON副本；3个本地.bak已连同用户原画校验后移到仓库外交接备份。另移除原始kingdomrush/assets和analysis目录，避免只删发布目录却继续在仓库分发旧副本。

用户未提交的原画与评估页不纳入本次提交；原始目录中被用户改过的2341.png已先备份到E:/kingdomrush-handoff/20261201-cc0-inventory/preserved-before-cleanup/。未作Git历史重写、未删除远端历史；如需清理公开历史，需另行确认迁移和历史重写方案。

## 实战验证的范围

原有17项单元测试保持不变；额外检查静态PNG尺寸、许可来源、运行声音及旧媒体指纹。browser.cjs需完成三关全部真实波次和普通金币流程，不通过强制won、删敌人、修改金币/生命/敌人数值来制造通关。页面教学交互专项使用独立测试场景，不能替代完整战斗通关。
