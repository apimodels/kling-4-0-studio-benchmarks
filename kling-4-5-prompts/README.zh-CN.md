# Kling 4.5 开源提示词与 X 实测视频合集（553 个案例）

收录整理自 X（Twitter）英/日/中/韩创作者的 **553 个去重 Kling 4.5 真实视频案例**：含 **116 条作者公开原提示词**、**82 条工作流拆解**与 **355 条高赞实测成片**。

- **在线可搜索静态库（GitHub Pages）**：https://apimodels.github.io/kling-4-0-studio-benchmarks/kling-4-5-prompts/
- **APIMODELS 中文提示词库**：https://apimodels.app/zh/kling-4-5-prompts
- **完整 JSON 数据集（CC BY 4.0）**：[prompts.json](../docs/kling-4-5-prompts/prompts.json)
- **Python API 零依赖调用示例**：[run_kling45_prompt.py](./run_kling45_prompt.py)

## APIMODELS 统一 API 计费一览（`kling-4.5` / `kling-4.5-preview`）

创建端点：`POST https://api.apimodels.app/v1/video/generations` · 查询端点：`GET https://api.apimodels.app/v1/video/generations?task_id=<data.taskId>`（`data.state == "completed"` 时取 `data.resultUrls[0]`）。`kling-4.5` 与永久别名 `kling-4.5-preview` 指向同一模型。

| 模式（参数写法） | 分辨率 | 单价 | 3 秒测试 | 15 秒 | 45 秒 | 说明 |
| --- | --- | --- | --- | --- | --- | --- |
| 草稿试镜模式（`"resolution": "480p"`） | 480p（848x480） | `$0.04165/秒` | `$0.125` | `$0.625` | `$1.874` | 快速验证分镜、口型与表演 |
| 1080p 成片（`"resolution": "1080p"`）/ 14 天原帧升清（`"draft_task_id"`） | 1080p（1888x1072） | `$0.25/秒` | `$0.75` | `$3.75` | `$11.25` | 14 天内传本账号 480p 成功任务 `taskId` 原构图升清（单独计费） |
| 失败或被拒任务 | 任意 | `$0.00` | `$0.00` | `$0.00` | `$0.00` | 失败自动不扣费 |

## 七大分类索引

| 分类 | Slug | 案例数 | 站内直达 |
| --- | --- | --- | --- |
| 45 秒长镜头与多切分镜 | `45s-long-form` | 98 | https://apimodels.app/zh/kling-4-5-prompts/45s-long-form |
| 电影运镜与动作特效 | `cinema-action-vfx` | 79 | https://apimodels.app/zh/kling-4-5-prompts/cinema-action-vfx |
| 动漫、二维与风格化三维 | `anime-stylized` | 37 | https://apimodels.app/zh/kling-4-5-prompts/anime-stylized |
| 多语种对白与短剧表演 | `dialogue-audio-drama` | 57 | https://apimodels.app/zh/kling-4-5-prompts/dialogue-audio-drama |
| 商业广告与商品展示 | `commercial-product` | 69 | https://apimodels.app/zh/kling-4-5-prompts/commercial-product |
| 图生视频与首尾帧控制 | `i2v-first-last-frame` | 165 | https://apimodels.app/zh/kling-4-5-prompts/i2v-first-last-frame |
| 模型横评与实测对比 | `benchmarks-comparisons` | 48 | https://apimodels.app/zh/kling-4-5-prompts/benchmarks-comparisons |

## 全部 553 个案例分类明细

### 45 秒长镜头与多切分镜（98 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-005 | `original` | `en` | 45s | 16:9 | @OrctonAI | [Kling 4.5 45 秒长镜头与多切分镜（@OrctonAI · 45s）](https://x.com/OrctonAI/status/2131341408787116173) |
| K45-006 | `original` | `en` | 45s | 16:9 | @Alin_Reaper05 | [Kling 4.5 45 秒长镜头与多切分镜（@Alin_Reaper05 · 45s）](https://x.com/Alin_Reaper05/status/2131407100454768841) |
| K45-010 | `original` | `en` | 45s | 9:16 | @GlitterPixely | [Kling 4.5 45 秒长镜头与多切分镜（@GlitterPixely · 45s）](https://x.com/GlitterPixely/status/2132308542375837805) |
| K45-013 | `original` | `tr` | 45s | 16:9 | @ozansihay | [Kling 4.5 45 秒长镜头与多切分镜（@ozansihay · 45s）](https://x.com/ozansihay/status/2132192164897796275) |
| K45-023 | `original` | `en` | 45s | 16:9 | @Alin_Reaper05 | [Kling 4.5 45 秒长镜头与多切分镜（@Alin_Reaper05 · 45s）](https://x.com/Alin_Reaper05/status/2132383621302440198) |
| K45-030 | `original` | `en` | 45s | 16:9 | @HBCoop_ | [Kling 4.5 45 秒长镜头与多切分镜（@HBCoop_ · 45s）](https://x.com/HBCoop_/status/2132219829042258103) |
| K45-035 | `original` | `en` | 45s | 16:9 | @CurieuxExplorer | [Kling 4.5 45 秒长镜头与多切分镜（@CurieuxExplorer · 45s）](https://x.com/CurieuxExplorer/status/2131387768886685996) |
| K45-045 | `original` | `en` | 27s | 16:9 | @Aygramm_ | [Kling 4.5 45 秒长镜头与多切分镜（@Aygramm_ · 27s）](https://x.com/Aygramm_/status/2132531508749746358) |
| K45-081 | `original` | `en` | 45s | 16:9 | @Diplomeme | [Kling 4.5 45 秒长镜头与多切分镜（@Diplomeme · 45s）](https://x.com/Diplomeme/status/2132520055258902958) |
| K45-099 | `original` | `en` | 121s | 9:16 | @jetnetcomtr | [Kling 4.5 45 秒长镜头与多切分镜（@jetnetcomtr · 121s）](https://x.com/jetnetcomtr/status/2132578713477038573) |
| K45-118 | `method` | `ja` | 45s | 16:9 | @studio_oneroom | [日区创作者 @studio_oneroom：45 秒长镜头与多切分镜（45s）](https://x.com/studio_oneroom/status/2132072499055837436) |
| K45-120 | `method` | `ja` | 45s | 16:9 | @DTcoporation | [日区创作者 @DTcoporation：45 秒长镜头与多切分镜（45s）](https://x.com/DTcoporation/status/2131593806323806355) |
| K45-124 | `method` | `ja` | 45s | 16:9 | @DTcoporation | [日区创作者 @DTcoporation：45 秒长镜头与多切分镜（45s）](https://x.com/DTcoporation/status/2132329605268931019) |
| K45-136 | `method` | `ja` | 26s | 16:9 | @tebasaki3D | [日区创作者 @tebasaki3D：45 秒长镜头与多切分镜（26s）](https://x.com/tebasaki3D/status/2131903953185182107) |
| K45-144 | `method` | `ja` | 45s | 21:9 | @h64g_ | [日区创作者 @h64g_：45 秒长镜头与多切分镜（45s）](https://x.com/h64g_/status/2131306957193793633) |
| K45-151 | `method` | `en` | 45s | 16:9 | @WuxiaRocks | [Kling 4.5 45 秒长镜头与多切分镜（@WuxiaRocks · 45s）](https://x.com/WuxiaRocks/status/2131707835939684365) |
| K45-159 | `method` | `ja` | 45s | 16:9 | @333mic999 | [日区创作者 @333mic999：45 秒长镜头与多切分镜（45s）](https://x.com/333mic999/status/2132487048988901829) |
| K45-167 | `method` | `ja` | 45s | 16:9 | @neco1751662 | [日区创作者 @neco1751662：45 秒长镜头与多切分镜（45s）](https://x.com/neco1751662/status/2131687577413714171) |
| K45-171 | `method` | `ko` | 53s | 16:9 | @newtake_korea | [韩区创作者 @newtake_korea：45 秒长镜头与多切分镜（53s）](https://x.com/newtake_korea/status/2132490805470531739) |
| K45-175 | `method` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：45 秒长镜头与多切分镜（45s）](https://x.com/Ryuki_Yano/status/2132470816394899773) |
| K45-185 | `method` | `en` | 45s | 16:9 | @AbemelechM | [Kling 4.5 45 秒长镜头与多切分镜（@AbemelechM · 45s）](https://x.com/AbemelechM/status/2132507985364623592) |
| K45-195 | `method` | `en` | 40s | 9:16 | @AI_Timemachine | [Kling 4.5 45 秒长镜头与多切分镜（@AI_Timemachine · 40s）](https://x.com/AI_Timemachine/status/2132520545304633850) |
| K45-199 | `excerpt` | `en` | 45s | 16:9 | @Artsvisiongb | [Kling 4.5 45 秒长镜头与多切分镜（@Artsvisiongb · 45s）](https://x.com/Artsvisiongb/status/2132185229800730888) |
| K45-210 | `excerpt` | `ja` | 45s | 16:9 | @beatjurny | [日区创作者 @beatjurny：45 秒长镜头与多切分镜（45s）](https://x.com/beatjurny/status/2131380818996277604) |
| K45-212 | `excerpt` | `en` | 45s | 4:3 | @Skyebrows | [Kling 4.5 45 秒长镜头与多切分镜（@Skyebrows · 45s）](https://x.com/Skyebrows/status/2132566616550543791) |
| K45-217 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：45 秒长镜头与多切分镜（45s）](https://x.com/Ryuki_Yano/status/2132267015515890149) |
| K45-224 | `excerpt` | `en` | 30s | 16:9 | @0xInk_ | [Kling 4.5 45 秒长镜头与多切分镜（@0xInk_ · 30s）](https://x.com/0xInk_/status/2132509583394656572) |
| K45-225 | `excerpt` | `ja` | 30s | 16:9 | @nbykos | [日区创作者 @nbykos：45 秒长镜头与多切分镜（30s）](https://x.com/nbykos/status/2131302528436572496) |
| K45-226 | `excerpt` | `ja` | 45s | 16:9 | @keshiAIart | [日区创作者 @keshiAIart：45 秒长镜头与多切分镜（45s）](https://x.com/keshiAIart/status/2132484829795271035) |
| K45-227 | `excerpt` | `ja` | 45s | 9:16 | @seiiiiiiiiiiru | [日区创作者 @seiiiiiiiiiiru：45 秒长镜头与多切分镜（45s）](https://x.com/seiiiiiiiiiiru/status/2131273255348523365) |
| K45-229 | `excerpt` | `en` | 45s | 16:9 | @BodySwapX | [Kling 4.5 45 秒长镜头与多切分镜（@BodySwapX · 45s）](https://x.com/BodySwapX/status/2132542727124394437) |
| K45-234 | `excerpt` | `ja` | 45s | 16:9 | @PPP_if | [日区创作者 @PPP_if：45 秒长镜头与多切分镜（45s）](https://x.com/PPP_if/status/2132029885501800611) |
| K45-237 | `excerpt` | `ar` | 42s | 16:9 | @3zdfy | [Kling 4.5 45 秒长镜头与多切分镜（@3zdfy · 42s）](https://x.com/3zdfy/status/2132478010129342574) |
| K45-240 | `excerpt` | `en` | 45s | 16:9 | @azed_ai | [Kling 4.5 45 秒长镜头与多切分镜（@azed_ai · 45s）](https://x.com/azed_ai/status/2131881714242965885) |
| K45-254 | `excerpt` | `ja` | 42s | 16:9 | @hibi_ai__ | [日区创作者 @hibi_ai__：45 秒长镜头与多切分镜（42s）](https://x.com/hibi_ai__/status/2131746835027079569) |
| K45-256 | `excerpt` | `en` | 45s | 16:9 | @opener_ai | [Kling 4.5 45 秒长镜头与多切分镜（@opener_ai · 45s）](https://x.com/opener_ai/status/2132319321284387221) |
| K45-259 | `excerpt` | `tl` | 45s | 16:9 | @musisemot | [Kling 4.5 45 秒长镜头与多切分镜（@musisemot · 45s）](https://x.com/musisemot/status/2132504820057842157) |
| K45-274 | `excerpt` | `en` | 49s | 16:9 | @FotachuARGUY | [Kling 4.5 45 秒长镜头与多切分镜（@FotachuARGUY · 49s）](https://x.com/FotachuARGUY/status/2132500876560351567) |
| K45-281 | `excerpt` | `ja` | 29s | 9:16 | @aoki_tosh | [日区创作者 @aoki_tosh：45 秒长镜头与多切分镜（29s）](https://x.com/aoki_tosh/status/2132501702020595965) |
| K45-282 | `excerpt` | `en` | 25s | 1:1 | @mariagpts_ | [Kling 4.5 45 秒长镜头与多切分镜（@mariagpts_ · 25s）](https://x.com/mariagpts_/status/2132585260840095996) |
| K45-285 | `excerpt` | `ja` | 30s | 16:9 | @genel_ai | [日区创作者 @genel_ai：45 秒长镜头与多切分镜（30s）](https://x.com/genel_ai/status/2131551194141311085) |
| K45-288 | `excerpt` | `en` | 45s | 16:9 | @kraqvoid | [Kling 4.5 45 秒长镜头与多切分镜（@kraqvoid · 45s）](https://x.com/kraqvoid/status/2132370002468544934) |
| K45-291 | `excerpt` | `ja` | 45s | 16:9 | @hiromi_sound | [日区创作者 @hiromi_sound：45 秒长镜头与多切分镜（45s）](https://x.com/hiromi_sound/status/2132254758824206417) |
| K45-294 | `excerpt` | `ja` | 45s | 16:9 | @h64g_ | [日区创作者 @h64g_：45 秒长镜头与多切分镜（45s）](https://x.com/h64g_/status/2131358211118960813) |
| K45-296 | `excerpt` | `ja` | 32s | 16:9 | @tebasaki3D | [日区创作者 @tebasaki3D：45 秒长镜头与多切分镜（32s）](https://x.com/tebasaki3D/status/2132459296697069778) |
| K45-302 | `excerpt` | `ja` | 45s | 16:9 | @333mic999 | [日区创作者 @333mic999：45 秒长镜头与多切分镜（45s）](https://x.com/333mic999/status/2131773687234003100) |
| K45-306 | `excerpt` | `en` | 45s | 16:9 | @bykareemking | [Kling 4.5 45 秒长镜头与多切分镜（@bykareemking · 45s）](https://x.com/bykareemking/status/2131477873613492658) |
| K45-308 | `excerpt` | `ja` | 45s | 16:9 | @seisei_ai_1st | [日区创作者 @seisei_ai_1st：45 秒长镜头与多切分镜（45s）](https://x.com/seisei_ai_1st/status/2131975133191647614) |
| K45-311 | `excerpt` | `en` | 45s | 16:9 | @hytmIA | [Kling 4.5 45 秒长镜头与多切分镜（@hytmIA · 45s）](https://x.com/hytmIA/status/2132582839451287676) |
| K45-312 | `excerpt` | `zh` | 45s | 3:4 | @sleepy0x13 | [Kling 4.5 3（45s）](https://x.com/sleepy0x13/status/2131589746812129759) |
| K45-313 | `excerpt` | `ja` | 44s | 16:9 | @wakawakkachan | [日区创作者 @wakawakkachan：45 秒长镜头与多切分镜（44s）](https://x.com/wakawakkachan/status/2132444075131609189) |
| K45-315 | `excerpt` | `en` | 45s | 16:9 | @Artedeingenio | [Kling 4.5 45 秒长镜头与多切分镜（@Artedeingenio · 45s）](https://x.com/Artedeingenio/status/2132504288853164543) |
| K45-326 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：45 秒长镜头与多切分镜（45s）](https://x.com/Ryuki_Yano/status/2132381534166606157) |
| K45-328 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：45 秒长镜头与多切分镜（45s）](https://x.com/Ryuki_Yano/status/2132315310154035694) |
| K45-332 | `excerpt` | `en` | 9s | 16:9 | @supervzyn | [Kling 4.5 45 秒长镜头与多切分镜（@supervzyn · 9s）](https://x.com/supervzyn/status/2132560261492183217) |
| K45-334 | `excerpt` | `ja` | 32s | 16:9 | @sankakuten91256 | [日区创作者 @sankakuten91256：45 秒长镜头与多切分镜（32s）](https://x.com/sankakuten91256/status/2132317609941156284) |
| K45-336 | `excerpt` | `en` | 15s | 9:16 | @JamilAI55 | [Kling 4.5 45 秒长镜头与多切分镜（@JamilAI55 · 15s）](https://x.com/JamilAI55/status/2132507393070358616) |
| K45-338 | `excerpt` | `en` | 45s | 16:9 | @katamaris4ever | [Kling 4.5 45 秒长镜头与多切分镜（@katamaris4ever · 45s）](https://x.com/katamaris4ever/status/2131454735546818825) |
| K45-339 | `excerpt` | `zh` | 42s | 16:9 | @ThanksuTrump | [Kling 4.5（42s）](https://x.com/ThanksuTrump/status/2132444439029379338) |
| K45-346 | `excerpt` | `en` | 45s | 16:9 | @Chengzilhy | [Kling 4.5 45 秒长镜头与多切分镜（@Chengzilhy · 45s）](https://x.com/Chengzilhy/status/2132516083601203637) |
| K45-348 | `excerpt` | `ja` | 45s | 9:16 | @alupbn121 | [日区创作者 @alupbn121：45 秒长镜头与多切分镜（45s）](https://x.com/alupbn121/status/2132462754133086621) |
| K45-349 | `excerpt` | `ja` | 30s | 16:9 | @_3912657840 | [日区创作者 @_3912657840：45 秒长镜头与多切分镜（30s）](https://x.com/_3912657840/status/2132494095604166842) |
| K45-350 | `excerpt` | `zh` | 42s | 16:9 | @jkjkjk3821889 | [kling 4.5（42s）](https://x.com/jkjkjk3821889/status/2132443981703446613) |
| K45-357 | `excerpt` | `en` | 30s | 9:16 | @DiabloNemesis | [Kling 4.5 45 秒长镜头与多切分镜（@DiabloNemesis · 30s）](https://x.com/DiabloNemesis/status/2132496189170016674) |
| K45-360 | `excerpt` | `ja` | 45s | 16:9 | @seiiiiiiiiiiru | [日区创作者 @seiiiiiiiiiiru：45 秒长镜头与多切分镜（45s）](https://x.com/seiiiiiiiiiiru/status/2131566660805079076) |
| K45-369 | `excerpt` | `en` | 45s | 16:9 | @FonBorri | [Kling 4.5 45 秒长镜头与多切分镜（@FonBorri · 45s）](https://x.com/FonBorri/status/2132277501770772629) |
| K45-383 | `excerpt` | `en` | 123s | 16:9 | @Yashkm77 | [Kling 4.5 45 秒长镜头与多切分镜（@Yashkm77 · 123s）](https://x.com/Yashkm77/status/2132566625631285499) |
| K45-395 | `excerpt` | `ja` | 40s | 9:16 | @DiDiDi0045 | [日区创作者 @DiDiDi0045：45 秒长镜头与多切分镜（40s）](https://x.com/DiDiDi0045/status/2132465593857306701) |
| K45-405 | `excerpt` | `en` | 45s | 16:9 | @94vanAI | [Kling 4.5 45 秒长镜头与多切分镜（@94vanAI · 45s）](https://x.com/94vanAI/status/2132524291568857146) |
| K45-411 | `excerpt` | `en` | 42s | 16:9 | @Tech_Apex0 | [Kling 4.5 45 秒长镜头与多切分镜（@Tech_Apex0 · 42s）](https://x.com/Tech_Apex0/status/2132512517578698772) |
| K45-418 | `excerpt` | `en` | 45s | 21:9 | @_wib_ | [Kling 4.5 45 秒长镜头与多切分镜（@_wib_ · 45s）](https://x.com/_wib_/status/2131874924629487798) |
| K45-419 | `excerpt` | `zh` | 45s | 16:9 | @kfthankyou | [Kling 4.5 45 秒长镜头与多切分镜实测（45s）](https://x.com/kfthankyou/status/2131941729842704442) |
| K45-422 | `excerpt` | `en` | 73s | 16:9 | @ahmd_jabr15225 | [Kling 4.5 45 秒长镜头与多切分镜（@ahmd_jabr15225 · 73s）](https://x.com/ahmd_jabr15225/status/2132579103895330842) |
| K45-430 | `excerpt` | `en` | 26s | 16:9 | @AprilAIChannel | [Kling 4.5 45 秒长镜头与多切分镜（@AprilAIChannel · 26s）](https://x.com/AprilAIChannel/status/2132422252754845941) |
| K45-435 | `excerpt` | `ko` | 45s | 1:1 | @mideum1004 | [韩区创作者 @mideum1004：45 秒长镜头与多切分镜（45s）](https://x.com/mideum1004/status/2132511753842110482) |
| K45-436 | `excerpt` | `tr` | 45s | 16:9 | @0kncn | [Kling 4.5 45 秒长镜头与多切分镜（@0kncn · 45s）](https://x.com/0kncn/status/2132582009935413427) |
| K45-438 | `excerpt` | `en` | 45s | 16:9 | @irierubz | [Kling 4.5 45 秒长镜头与多切分镜（@irierubz · 45s）](https://x.com/irierubz/status/2132583921368084711) |
| K45-444 | `excerpt` | `ja` | 9s | 16:9 | @poruru_ai | [日区创作者 @poruru_ai：45 秒长镜头与多切分镜（9s）](https://x.com/poruru_ai/status/2132522547430424952) |
| K45-455 | `excerpt` | `en` | 45s | 16:9 | @itamkio | [Kling 4.5 45 秒长镜头与多切分镜（@itamkio · 45s）](https://x.com/itamkio/status/2131953461080027432) |
| K45-462 | `excerpt` | `ja` | 45s | 16:9 | @ukopami | [日区创作者 @ukopami：45 秒长镜头与多切分镜（45s）](https://x.com/ukopami/status/2132566279815135330) |
| K45-475 | `excerpt` | `zh` | 30s | 3:4 | @mmlong8 | [Kling 4.5（30s）](https://x.com/mmlong8/status/2132451551482720344) |
| K45-486 | `excerpt` | `en` | 45s | 1:1 | @yvstudio_ | [Kling 4.5 45 秒长镜头与多切分镜（@yvstudio_ · 45s）](https://x.com/yvstudio_/status/2132578138295255433) |
| K45-487 | `excerpt` | `en` | 185s | 16:9 | @LightmodeIsha | [Kling 4.5 45 秒长镜头与多切分镜（@LightmodeIsha · 185s）](https://x.com/LightmodeIsha/status/2132521276896170115) |
| K45-488 | `excerpt` | `en` | 45s | 16:9 | @vonelus | [Kling 4.5 45 秒长镜头与多切分镜（@vonelus · 45s）](https://x.com/vonelus/status/2132582894397001748) |
| K45-490 | `excerpt` | `ja` | 45s | 16:9 | @kinopioai_ai | [日区创作者 @kinopioai_ai：45 秒长镜头与多切分镜（45s）](https://x.com/kinopioai_ai/status/2132514905777725464) |
| K45-492 | `excerpt` | `zh` | 29s | 3:4 | @mmlong8 | [Kling 4.5（29s）](https://x.com/mmlong8/status/2131293205631246635) |
| K45-497 | `excerpt` | `en` | 25s | 16:9 | @HBCoop_ | [Kling 4.5 45 秒长镜头与多切分镜（@HBCoop_ · 25s）](https://x.com/HBCoop_/status/2132491898447392912) |
| K45-500 | `excerpt` | `ja` | 45s | 16:9 | @tetumemo | [日区创作者 @tetumemo：45 秒长镜头与多切分镜（45s）](https://x.com/tetumemo/status/2132426643704824178) |
| K45-501 | `excerpt` | `ja` | 41s | 16:9 | @bosusensei2 | [日区创作者 @bosusensei2：45 秒长镜头与多切分镜（41s）](https://x.com/bosusensei2/status/2132490947065946265) |
| K45-504 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：45 秒长镜头与多切分镜（46s）](https://x.com/FalconG_J/status/2132092240499765450) |
| K45-512 | `excerpt` | `zh` | 42s | 16:9 | @bbu66396115 | [Kling 4.5（42s）](https://x.com/bbu66396115/status/2132470001529737472) |
| K45-533 | `excerpt` | `tl` | 30s | 16:9 | @celsi_art | [Kling 4.5 45 秒长镜头与多切分镜（@celsi_art · 30s）](https://x.com/celsi_art/status/2132511867054809194) |
| K45-535 | `excerpt` | `ja` | 35s | 16:9 | @double_burger_2 | [日区创作者 @double_burger_2：45 秒长镜头与多切分镜（35s）](https://x.com/double_burger_2/status/2132573591992418575) |
| K45-537 | `excerpt` | `ko` | 45s | 16:9 | @NiramanaAI | [韩区创作者 @NiramanaAI：45 秒长镜头与多切分镜（45s）](https://x.com/NiramanaAI/status/2131628012898746647) |
| K45-541 | `excerpt` | `en` | 45s | 16:9 | @AbemelechM | [Kling 4.5 45 秒长镜头与多切分镜（@AbemelechM · 45s）](https://x.com/AbemelechM/status/2132509385805205972) |
| K45-550 | `excerpt` | `fr` | 43s | 16:9 | @Millionla | [Kling 4.5 45 秒长镜头与多切分镜（@Millionla · 43s）](https://x.com/Millionla/status/2132522091576496367) |
| K45-551 | `excerpt` | `en` | 45s | 16:9 | @sehosohn | [Kling 4.5 45 秒长镜头与多切分镜（@sehosohn · 45s）](https://x.com/sehosohn/status/2132521686021108160) |
| K45-553 | `excerpt` | `en` | 45s | 16:9 | @FableForge_AI | [Kling 4.5 45 秒长镜头与多切分镜（@FableForge_AI · 45s）](https://x.com/FableForge_AI/status/2132585188517629975) |

### 电影运镜与动作特效（79 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-022 | `original` | `en` | 45s | 16:9 | @AI__TSUBAKI | [Kling 4.5 电影运镜与动作特效（@AI__TSUBAKI · 45s）](https://x.com/AI__TSUBAKI/status/2131365359529918498) |
| K45-029 | `original` | `ja` | 45s | 16:9 | @studio_oneroom | [日区创作者 @studio_oneroom：电影运镜与动作特效（45s）](https://x.com/studio_oneroom/status/2132441537543815294) |
| K45-038 | `original` | `ja` | 45s | 16:9 | @renataro9 | [日区创作者 @renataro9：电影运镜与动作特效（45s）](https://x.com/renataro9/status/2131587410303844825) |
| K45-043 | `original` | `en` | 45s | 16:9 | @steftranquillin | [Kling 4.5 电影运镜与动作特效（@steftranquillin · 45s）](https://x.com/steftranquillin/status/2131821036559605770) |
| K45-044 | `original` | `en` | 167s | 16:9 | @davincisdigital | [Kling 4.5 电影运镜与动作特效（@davincisdigital · 167s）](https://x.com/davincisdigital/status/2131379976221995440) |
| K45-055 | `original` | `en` | 45s | 16:9 | @imvn_noir | [Kling 4.5 电影运镜与动作特效（@imvn_noir · 45s）](https://x.com/imvn_noir/status/2131388101562114108) |
| K45-058 | `original` | `ja` | 60s | 16:9 | @xc5_ | [日区创作者 @xc5_：电影运镜与动作特效（60s）](https://x.com/xc5_/status/2132512273164099735) |
| K45-067 | `original` | `en` | 15s | 16:9 | @sheyladess | [Kling 4.5 电影运镜与动作特效（@sheyladess · 15s）](https://x.com/sheyladess/status/2132560584428118263) |
| K45-076 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [日区创作者 @not_fukuda：电影运镜与动作特效（45s）](https://x.com/not_fukuda/status/2131797712106639781) |
| K45-079 | `original` | `en` | 45s | 9:16 | @technoundrworld | [Kling 4.5 电影运镜与动作特效（@technoundrworld · 45s）](https://x.com/technoundrworld/status/2131281192033157625) |
| K45-093 | `original` | `zh` | 45s | 16:9 | @Minsi_AI | [Kling 4.5 电影运镜与动作特效实测（45s）](https://x.com/Minsi_AI/status/2131646691585777951) |
| K45-096 | `original` | `en` | 23s | 9:16 | @NiramanaAI | [Kling 4.5 电影运镜与动作特效（@NiramanaAI · 23s）](https://x.com/NiramanaAI/status/2131621871867322691) |
| K45-115 | `original` | `en` | 8s | 4:3 | @BeyondCtx | [Kling 4.5 电影运镜与动作特效（@BeyondCtx · 8s）](https://x.com/BeyondCtx/status/2132518513680212065) |
| K45-125 | `method` | `en` | 45s | 16:9 | @FellMentKE | [Kling 4.5 电影运镜与动作特效（@FellMentKE · 45s）](https://x.com/FellMentKE/status/2132497216862663077) |
| K45-127 | `method` | `ja` | 45s | 16:9 | @DTcoporation | [日区创作者 @DTcoporation：电影运镜与动作特效（45s）](https://x.com/DTcoporation/status/2131418024666361956) |
| K45-129 | `method` | `en` | 15s | 16:9 | @AIwithkhan | [Kling 4.5 电影运镜与动作特效（@AIwithkhan · 15s）](https://x.com/AIwithkhan/status/2132506241352274275) |
| K45-130 | `method` | `ja` | 45s | 16:9 | @agi_aibusi | [日区创作者 @agi_aibusi：电影运镜与动作特效（45s）](https://x.com/agi_aibusi/status/2131699087586328885) |
| K45-138 | `method` | `ja` | 15s | 16:9 | @neco1751662 | [日区创作者 @neco1751662：电影运镜与动作特效（15s）](https://x.com/neco1751662/status/2131405987907338435) |
| K45-141 | `method` | `ja` | 20s | 1:1 | @Toshi_nyaruo_AI | [日区创作者 @Toshi_nyaruo_AI：电影运镜与动作特效（20s）](https://x.com/Toshi_nyaruo_AI/status/2131691758748869019) |
| K45-143 | `method` | `zh` | 45s | 16:9 | @xiaohu | [Kling 4.5（45s）](https://x.com/xiaohu/status/2132494786926133459) |
| K45-145 | `method` | `en` | 15s | 16:9 | @iamrealsnow | [Kling 4.5 电影运镜与动作特效（@iamrealsnow · 15s）](https://x.com/iamrealsnow/status/2132510276453109916) |
| K45-150 | `method` | `en` | 11s | 16:9 | @FlyoverBase | [Kling 4.5 电影运镜与动作特效（@FlyoverBase · 11s）](https://x.com/FlyoverBase/status/2131532760351404052) |
| K45-152 | `method` | `en` | 15s | 1:1 | @opener_ai | [Kling 4.5 电影运镜与动作特效（@opener_ai · 15s）](https://x.com/opener_ai/status/2131541783331164350) |
| K45-156 | `method` | `ja` | 45s | 16:9 | @wtry1102 | [日区创作者 @wtry1102：电影运镜与动作特效（45s）](https://x.com/wtry1102/status/2131726070881935548) |
| K45-186 | `method` | `ko` | 22s | 9:16 | @NiramanaAI | [韩区创作者 @NiramanaAI：电影运镜与动作特效（22s）](https://x.com/NiramanaAI/status/2131627881545822232) |
| K45-187 | `method` | `en` | 15s | 16:9 | @88C888 | [Kling 4.5 电影运镜与动作特效（@88C888 · 15s）](https://x.com/88C888/status/2132511262886289671) |
| K45-200 | `excerpt` | `en` | 45s | 16:9 | @felixsanzm | [Kling 4.5 电影运镜与动作特效（@felixsanzm · 45s）](https://x.com/felixsanzm/status/2131463355365732422) |
| K45-203 | `excerpt` | `ja` | 14s | 9:16 | @nbykos | [日区创作者 @nbykos：电影运镜与动作特效（14s）](https://x.com/nbykos/status/2131304368188330094) |
| K45-204 | `excerpt` | `zh` | 77s | 16:9 | @niulaibaola | [cg 4.5 Preview（77s）](https://x.com/niulaibaola/status/2132334738216296730) |
| K45-208 | `excerpt` | `ja` | 20s | 16:9 | @nbykos | [日区创作者 @nbykos：电影运镜与动作特效（20s）](https://x.com/nbykos/status/2131296003777294407) |
| K45-213 | `excerpt` | `ja` | 42s | 16:9 | @SSSS_CRYPTOMAN | [日区创作者 @SSSS_CRYPTOMAN：电影运镜与动作特效（42s）](https://x.com/SSSS_CRYPTOMAN/status/2132279412309848560) |
| K45-216 | `excerpt` | `ja` | 45s | 16:9 | @towya_aillust | [日区创作者 @towya_aillust：电影运镜与动作特效（45s）](https://x.com/towya_aillust/status/2131720079981310390) |
| K45-218 | `excerpt` | `en` | 180s | 16:9 | @Kling_ai | [Kling 4.5 电影运镜与动作特效（@Kling_ai · 180s）](https://x.com/Kling_ai/status/2132489260481613928) |
| K45-222 | `excerpt` | `ja` | 45s | 16:9 | @ryo05m | [日区创作者 @ryo05m：电影运镜与动作特效（45s）](https://x.com/ryo05m/status/2132042476542456159) |
| K45-228 | `excerpt` | `ja` | 10s | 3:4 | @nbykos | [日区创作者 @nbykos：电影运镜与动作特效（10s）](https://x.com/nbykos/status/2131301244316868647) |
| K45-233 | `excerpt` | `zh` | 45s | 16:9 | @niulaibaola | [4.5,AI（45s）](https://x.com/niulaibaola/status/2132298635987808754) |
| K45-239 | `excerpt` | `en` | 45s | 16:9 | @dee_naliaks | [Kling 4.5 电影运镜与动作特效（@dee_naliaks · 45s）](https://x.com/dee_naliaks/status/2132498622650671365) |
| K45-244 | `excerpt` | `en` | 45s | 16:9 | @WuxiaRocks | [Kling 4.5 电影运镜与动作特效（@WuxiaRocks · 45s）](https://x.com/WuxiaRocks/status/2131554038642847857) |
| K45-248 | `excerpt` | `ja` | 30s | 16:9 | @dave392750 | [日区创作者 @dave392750：电影运镜与动作特效（30s）](https://x.com/dave392750/status/2131688903170273295) |
| K45-257 | `excerpt` | `en` | 14s | 9:16 | @AIwithSynthia | [Kling 4.5 电影运镜与动作特效（@AIwithSynthia · 14s）](https://x.com/AIwithSynthia/status/2132512547358335419) |
| K45-260 | `excerpt` | `en` | 45s | 16:9 | @WuxiaRocks | [Kling 4.5 电影运镜与动作特效（@WuxiaRocks · 45s）](https://x.com/WuxiaRocks/status/2131636748774166987) |
| K45-262 | `excerpt` | `zh` | 45s | 21:9 | @xiaohu | [Kling 4.5（45s）](https://x.com/xiaohu/status/2131362694494388585) |
| K45-269 | `excerpt` | `en` | 45s | 16:9 | @felixsanzm | [Kling 4.5 电影运镜与动作特效（@felixsanzm · 45s）](https://x.com/felixsanzm/status/2131771843698630947) |
| K45-272 | `excerpt` | `ja` | 23s | 16:9 | @onofumi_AI | [日区创作者 @onofumi_AI：电影运镜与动作特效（23s）](https://x.com/onofumi_AI/status/2131265906336796853) |
| K45-278 | `excerpt` | `ja` | 46s | 16:9 | @Nokosu_kansoku | [日区创作者 @Nokosu_kansoku：电影运镜与动作特效（46s）](https://x.com/Nokosu_kansoku/status/2131901925570556329) |
| K45-280 | `excerpt` | `en` | 15s | 16:9 | @SimplyAnnisa | [Kling 4.5 电影运镜与动作特效（@SimplyAnnisa · 15s）](https://x.com/SimplyAnnisa/status/2132505181917249790) |
| K45-297 | `excerpt` | `en` | 15s | 16:9 | @mariwyul | [Kling 4.5 电影运镜与动作特效（@mariwyul · 15s）](https://x.com/mariwyul/status/2132560036224205291) |
| K45-301 | `excerpt` | `en` | 15s | 16:9 | @Thiagorguez | [Kling 4.5 电影运镜与动作特效（@Thiagorguez · 15s）](https://x.com/Thiagorguez/status/2132560431034360000) |
| K45-320 | `excerpt` | `en` | 10s | 1:1 | @zodchiii | [Kling 4.5 电影运镜与动作特效（@zodchiii · 10s）](https://x.com/zodchiii/status/2132518452141416514) |
| K45-323 | `excerpt` | `en` | 20s | 21:9 | @os_orabi | [Kling 4.5 电影运镜与动作特效（@os_orabi · 20s）](https://x.com/os_orabi/status/2132513449150173410) |
| K45-333 | `excerpt` | `en` | 15s | 16:9 | @RizwanAly07 | [Kling 4.5 电影运镜与动作特效（@RizwanAly07 · 15s）](https://x.com/RizwanAly07/status/2132511464317747506) |
| K45-340 | `excerpt` | `zh` | 45s | 16:9 | @nanyuan0412 | [Kling 4.5 电影运镜与动作特效实测（45s）](https://x.com/nanyuan0412/status/2132500804649271638) |
| K45-343 | `excerpt` | `ja` | 15s | 16:9 | @challenger_ND | [日区创作者 @challenger_ND：电影运镜与动作特效（15s）](https://x.com/challenger_ND/status/2132257804249620661) |
| K45-344 | `excerpt` | `en` | 45s | 1:1 | @TechieBySA | [Kling 4.5 电影运镜与动作特效（@TechieBySA · 45s）](https://x.com/TechieBySA/status/2132584999790735855) |
| K45-352 | `excerpt` | `ja` | 10s | 3:4 | @nagin2ko | [日区创作者 @nagin2ko：电影运镜与动作特效（10s）](https://x.com/nagin2ko/status/2132575045960814941) |
| K45-373 | `excerpt` | `ja` | 45s | 16:9 | @SSSS_CRYPTOMAN | [日区创作者 @SSSS_CRYPTOMAN：电影运镜与动作特效（45s）](https://x.com/SSSS_CRYPTOMAN/status/2132396136497553791) |
| K45-388 | `excerpt` | `en` | 20s | 16:9 | @Dayzer__ | [Kling 4.5 电影运镜与动作特效（@Dayzer__ · 20s）](https://x.com/Dayzer__/status/2132558371215814823) |
| K45-400 | `excerpt` | `en` | 15s | 16:9 | @AlexM12jx | [Kling 4.5 电影运镜与动作特效（@AlexM12jx · 15s）](https://x.com/AlexM12jx/status/2132510121930740112) |
| K45-404 | `excerpt` | `en` | 15s | 16:9 | @mirali6is | [Kling 4.5 电影运镜与动作特效（@mirali6is · 15s）](https://x.com/mirali6is/status/2132515804881314234) |
| K45-414 | `excerpt` | `ja` | 69s | 16:9 | @yarakashiyama_ | [日区创作者 @yarakashiyama_：电影运镜与动作特效（69s）](https://x.com/yarakashiyama_/status/2132585168032407958) |
| K45-416 | `excerpt` | `ja` | 45s | 4:3 | @getkomusen | [日区创作者 @getkomusen：电影运镜与动作特效（45s）](https://x.com/getkomusen/status/2132581395377635630) |
| K45-417 | `excerpt` | `zh` | 30s | 16:9 | @lanshu | [Kling 4.5 45s（30s）](https://x.com/lanshu/status/2132255865206092234) |
| K45-425 | `excerpt` | `ja` | 25s | 16:9 | @nbykos | [日区创作者 @nbykos：电影运镜与动作特效（25s）](https://x.com/nbykos/status/2132585191768232394) |
| K45-434 | `excerpt` | `en` | 15s | 16:9 | @jji1jj | [Kling 4.5 电影运镜与动作特效（@jji1jj · 15s）](https://x.com/jji1jj/status/2132510392689869093) |
| K45-450 | `excerpt` | `zh` | 15s | 9:16 | @mmlong8 | [Kling 4.5（15s）](https://x.com/mmlong8/status/2131406760749785491) |
| K45-463 | `excerpt` | `en` | 45s | 16:9 | @b1rkh0ff | [Kling 4.5 电影运镜与动作特效（@b1rkh0ff · 45s）](https://x.com/b1rkh0ff/status/2132582510374650235) |
| K45-469 | `excerpt` | `en` | 44s | 16:9 | @ivnways | [Kling 4.5 电影运镜与动作特效（@ivnways · 44s）](https://x.com/ivnways/status/2132515172606460233) |
| K45-472 | `excerpt` | `ja` | 15s | 16:9 | @applete77191758 | [日区创作者 @applete77191758：电影运镜与动作特效（15s）](https://x.com/applete77191758/status/2132497402846400946) |
| K45-473 | `excerpt` | `ja` | 45s | 16:9 | @Mayone_Iz12 | [日区创作者 @Mayone_Iz12：电影运镜与动作特效（45s）](https://x.com/Mayone_Iz12/status/2132506373015691274) |
| K45-478 | `excerpt` | `en` | 15s | 16:9 | @girlxid | [Kling 4.5 电影运镜与动作特效（@girlxid · 15s）](https://x.com/girlxid/status/2132506463390035983) |
| K45-493 | `excerpt` | `zh` | 20s | 4:3 | @mmlong8 | [Kling 4.5（20s）](https://x.com/mmlong8/status/2131296798467879206) |
| K45-495 | `excerpt` | `ko` | 15s | 1:1 | @grrrr619 | [韩区创作者 @grrrr619：电影运镜与动作特效（15s）](https://x.com/grrrr619/status/2132330041929580633) |
| K45-505 | `excerpt` | `en` | 15s | 16:9 | @Bisma7465 | [Kling 4.5 电影运镜与动作特效（@Bisma7465 · 15s）](https://x.com/Bisma7465/status/2132513071583080892) |
| K45-517 | `excerpt` | `en` | 15s | 16:9 | @ai_anothony | [Kling 4.5 电影运镜与动作特效（@ai_anothony · 15s）](https://x.com/ai_anothony/status/2132512107057078553) |
| K45-520 | `excerpt` | `en` | 15s | 16:9 | @ryanCarerhq1 | [Kling 4.5 电影运镜与动作特效（@ryanCarerhq1 · 15s）](https://x.com/ryanCarerhq1/status/2132513417147580422) |
| K45-527 | `excerpt` | `en` | 18s | 16:9 | @Claireb_Ai | [Kling 4.5 电影运镜与动作特效（@Claireb_Ai · 18s）](https://x.com/Claireb_Ai/status/2132515316177731918) |
| K45-531 | `excerpt` | `en` | 3s | 16:9 | @NigelWatsonTFTC | [Kling 4.5 电影运镜与动作特效（@NigelWatsonTFTC · 3s）](https://x.com/NigelWatsonTFTC/status/2132511405748478240) |
| K45-542 | `excerpt` | `zh` | 45s | 16:9 | @jiajunfree | [4.5 Preview 45 #AI（45s）](https://x.com/jiajunfree/status/2132350277462470914) |
| K45-546 | `excerpt` | `en` | 15s | 16:9 | @Mr_Aiden_Ai | [Kling 4.5 电影运镜与动作特效（@Mr_Aiden_Ai · 15s）](https://x.com/Mr_Aiden_Ai/status/2132519804686966877) |

### 动漫、二维与风格化三维（37 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-066 | `original` | `en` | 30s | 16:9 | @lakaipro | [Kling 4.5 动漫与风格化动画（@lakaipro · 30s）](https://x.com/lakaipro/status/2132555460364714011) |
| K45-074 | `original` | `zh` | 30s | 16:9 | @Jackmudr | [Kling 4.5 动漫与风格化动画实测（30s）](https://x.com/Jackmudr/status/2132424610163327108) |
| K45-091 | `original` | `en` | 50s | 16:9 | @OfirBrown | [Kling 4.5 动漫与风格化动画（@OfirBrown · 50s）](https://x.com/OfirBrown/status/2132315499115446457) |
| K45-105 | `original` | `ja` | 28s | 16:9 | @SLT_OFFICIAL_JP | [日区创作者 @SLT_OFFICIAL_JP：动漫与风格化动画（28s）](https://x.com/SLT_OFFICIAL_JP/status/2132124854447198619) |
| K45-168 | `method` | `ja` | 20s | 16:9 | @sankakuten91256 | [日区创作者 @sankakuten91256：动漫与风格化动画（20s）](https://x.com/sankakuten91256/status/2132472564828238243) |
| K45-201 | `excerpt` | `en` | 42s | 16:9 | @YaseenK7212 | [Kling 4.5 动漫与风格化动画（@YaseenK7212 · 42s）](https://x.com/YaseenK7212/status/2132440228300214604) |
| K45-209 | `excerpt` | `ja` | 11s | 16:9 | @28inkya | [日区创作者 @28inkya：动漫与风格化动画（11s）](https://x.com/28inkya/status/2131775924614152685) |
| K45-221 | `excerpt` | `en` | 42s | 16:9 | @SarcasticIsabel | [Kling 4.5 动漫与风格化动画（@SarcasticIsabel · 42s）](https://x.com/SarcasticIsabel/status/2132575699001389339) |
| K45-231 | `excerpt` | `en` | 62s | 16:9 | @saizarkzs | [Kling 4.5 动漫与风格化动画（@saizarkzs · 62s）](https://x.com/saizarkzs/status/2132514488046018661) |
| K45-263 | `excerpt` | `ja` | 45s | 16:9 | @towya_aillust | [日区创作者 @towya_aillust：动漫与风格化动画（45s）](https://x.com/towya_aillust/status/2131787007588438502) |
| K45-264 | `excerpt` | `zh` | 311s | 21:9 | @xiaohu | [Kling 4.5 动漫与风格化动画实测（311s）](https://x.com/xiaohu/status/2131410134723383471) |
| K45-266 | `excerpt` | `ja` | 120s | 16:9 | @dave392750 | [日区创作者 @dave392750：动漫与风格化动画（120s）](https://x.com/dave392750/status/2131956540777341136) |
| K45-276 | `excerpt` | `ja` | 19s | 1:1 | @nbykos | [日区创作者 @nbykos：动漫与风格化动画（19s）](https://x.com/nbykos/status/2132384024283005093) |
| K45-289 | `excerpt` | `ja` | 40s | 16:9 | @SSSS_CRYPTOMAN | [日区创作者 @SSSS_CRYPTOMAN：动漫与风格化动画（40s）](https://x.com/SSSS_CRYPTOMAN/status/2132267559143842075) |
| K45-298 | `excerpt` | `ja` | 45s | 16:9 | @SSSS_CRYPTOMAN | [日区创作者 @SSSS_CRYPTOMAN：动漫与风格化动画（45s）](https://x.com/SSSS_CRYPTOMAN/status/2132025915878388020) |
| K45-300 | `excerpt` | `ja` | 14s | 3:4 | @masukarasulove | [日区创作者 @masukarasulove：动漫与风格化动画（14s）](https://x.com/masukarasulove/status/2132435704206798862) |
| K45-304 | `excerpt` | `ja` | 85s | 16:9 | @TechTalkNAVI | [日区创作者 @TechTalkNAVI：动漫与风格化动画（85s）](https://x.com/TechTalkNAVI/status/2132042278189642216) |
| K45-337 | `excerpt` | `zh` | 32s | 16:9 | @happy20250912 | [45 ++Renoise Kling 4.5@renoiseai（32s）](https://x.com/happy20250912/status/2132487510727229754) |
| K45-347 | `excerpt` | `en` | 10s | 1:1 | @dyfwsammy | [Kling 4.5 动漫与风格化动画（@dyfwsammy · 10s）](https://x.com/dyfwsammy/status/2132520949283184941) |
| K45-385 | `excerpt` | `zh` | 45s | 1:1 | @derek_wall90176 | [4.5 Priview（45s）](https://x.com/derek_wall90176/status/2131312225348723151) |
| K45-392 | `excerpt` | `en` | 45s | 16:9 | @TechyTricksAI | [Kling 4.5 动漫与风格化动画（@TechyTricksAI · 45s）](https://x.com/TechyTricksAI/status/2132532390484463806) |
| K45-401 | `excerpt` | `en` | 45s | 16:9 | @dinggenius2202 | [Kling 4.5 动漫与风格化动画（@dinggenius2202 · 45s）](https://x.com/dinggenius2202/status/2132512438847185272) |
| K45-402 | `excerpt` | `ja` | 50s | 16:9 | @TechTalkNAVI | [日区创作者 @TechTalkNAVI：动漫与风格化动画（50s）](https://x.com/TechTalkNAVI/status/2132508645753803132) |
| K45-412 | `excerpt` | `en` | 15s | 3:4 | @ForAllaNov | [Kling 4.5 动漫与风格化动画（@ForAllaNov · 15s）](https://x.com/ForAllaNov/status/2131846679360119004) |
| K45-423 | `excerpt` | `en` | 45s | 16:9 | @HeTeng66261 | [Kling 4.5 动漫与风格化动画（@HeTeng66261 · 45s）](https://x.com/HeTeng66261/status/2132369502231023704) |
| K45-437 | `excerpt` | `zh` | 183s | 16:9 | @ADKinsoMaD | [Kling 4.5 动漫与风格化动画实测（183s）](https://x.com/ADKinsoMaD/status/2132537491395907815) |
| K45-443 | `excerpt` | `en` | 9s | 3:4 | @cyberbose_ai | [Kling 4.5 动漫与风格化动画（@cyberbose_ai · 9s）](https://x.com/cyberbose_ai/status/2132516332189196565) |
| K45-456 | `excerpt` | `en` | 32s | 16:9 | @kwirk_ai | [Kling 4.5 动漫与风格化动画（@kwirk_ai · 32s）](https://x.com/kwirk_ai/status/2132513363611836520) |
| K45-468 | `excerpt` | `ja` | 45s | 16:9 | @MoveHiro1219 | [日区创作者 @MoveHiro1219：动漫与风格化动画（45s）](https://x.com/MoveHiro1219/status/2132529329087353149) |
| K45-489 | `excerpt` | `en` | 45s | 16:9 | @R8CH8Yang | [Kling 4.5 动漫与风格化动画（@R8CH8Yang · 45s）](https://x.com/R8CH8Yang/status/2132582720056565774) |
| K45-502 | `excerpt` | `zh` | 30s | 3:4 | @AyccAI | [Kling 4.5（30s）](https://x.com/AyccAI/status/2132296019044134937) |
| K45-508 | `excerpt` | `zh` | 15s | 16:9 | @0xCaib | [kling 4.5（15s）](https://x.com/0xCaib/status/2132521899423080537) |
| K45-514 | `excerpt` | `ja` | 30s | 4:3 | @nanohana_hanana | [日区创作者 @nanohana_hanana：动漫与风格化动画（30s）](https://x.com/nanohana_hanana/status/2132495435734646943) |
| K45-515 | `excerpt` | `zh` | 45s | 21:9 | @esrhengwu | [Kling 4.5 动漫与风格化动画实测（45s）](https://x.com/esrhengwu/status/2132518061173510460) |
| K45-523 | `excerpt` | `en` | 10s | 16:9 | @StableArtAI | [Kling 4.5 动漫与风格化动画（@StableArtAI · 10s）](https://x.com/StableArtAI/status/2132500795106922844) |
| K45-526 | `excerpt` | `zh` | 45s | 16:9 | @0x5668 | [Kling 4.5 动漫与风格化动画实测（45s）](https://x.com/0x5668/status/2132459550012063998) |
| K45-548 | `excerpt` | `en` | 24s | 21:9 | @dinggenius2202 | [Kling 4.5 动漫与风格化动画（@dinggenius2202 · 24s）](https://x.com/dinggenius2202/status/2132580134800736640) |

### 多语种对白与短剧表演（57 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-004 | `original` | `en` | 38s | 16:9 | @techhalla | [Kling 4.5 多语种对白与短剧（@techhalla · 38s）](https://x.com/techhalla/status/2131699904825184617) |
| K45-011 | `original` | `en` | 15s | 16:9 | @umesh_ai | [Kling 4.5 多语种对白与短剧（@umesh_ai · 15s）](https://x.com/umesh_ai/status/2131292990962549182) |
| K45-026 | `original` | `en` | 26s | 16:9 | @DataChaz | [Kling 4.5 多语种对白与短剧（@DataChaz · 26s）](https://x.com/DataChaz/status/2132573568601133361) |
| K45-031 | `original` | `en` | 10s | 16:9 | @gillesguerraz | [Kling 4.5 多语种对白与短剧（@gillesguerraz · 10s）](https://x.com/gillesguerraz/status/2131416055134216523) |
| K45-042 | `original` | `en` | 45s | 16:9 | @AngryTomtweets | [Kling 4.5 多语种对白与短剧（@AngryTomtweets · 45s）](https://x.com/AngryTomtweets/status/2132495663686623509) |
| K45-048 | `original` | `en` | 45s | 16:9 | @fAIkout | [Kling 4.5 多语种对白与短剧（@fAIkout · 45s）](https://x.com/fAIkout/status/2131487967512584586) |
| K45-056 | `original` | `en` | 45s | 3:4 | @Shinebynous | [Kling 4.5 多语种对白与短剧（@Shinebynous · 45s）](https://x.com/Shinebynous/status/2132412046817779757) |
| K45-059 | `original` | `en` | 45s | 16:9 | @HowThingsWork_ | [Kling 4.5 多语种对白与短剧（@HowThingsWork_ · 45s）](https://x.com/HowThingsWork_/status/2132506248192893261) |
| K45-062 | `original` | `ja` | 194s | 16:9 | @TechTalkNAVI | [日区创作者 @TechTalkNAVI：多语种对白与短剧（194s）](https://x.com/TechTalkNAVI/status/2131543345554157882) |
| K45-064 | `original` | `en` | 45s | 16:9 | @alfariz220 | [Kling 4.5 多语种对白与短剧（@alfariz220 · 45s）](https://x.com/alfariz220/status/2132516085077602610) |
| K45-073 | `original` | `en` | 45s | 16:9 | @HowThingsWork_ | [Kling 4.5 多语种对白与短剧（@HowThingsWork_ · 45s）](https://x.com/HowThingsWork_/status/2132506250495627400) |
| K45-082 | `original` | `en` | 45s | 16:9 | @kicknost | [Kling 4.5 多语种对白与短剧（@kicknost · 45s）](https://x.com/kicknost/status/2132575149077762265) |
| K45-087 | `original` | `en` | 45s | 9:16 | @aiartmy | [Kling 4.5 多语种对白与短剧（@aiartmy · 45s）](https://x.com/aiartmy/status/2132200848126001286) |
| K45-090 | `original` | `en` | 41s | 9:16 | @katsukokoisoai | [Kling 4.5 多语种对白与短剧（@katsukokoisoai · 41s）](https://x.com/katsukokoisoai/status/2132164851141157151) |
| K45-098 | `original` | `en` | 45s | 16:9 | @iamrealsnow | [Kling 4.5 多语种对白与短剧（@iamrealsnow · 45s）](https://x.com/iamrealsnow/status/2132582159718433134) |
| K45-107 | `original` | `en` | 38s | 16:9 | @AlphaByPablo | [Kling 4.5 多语种对白与短剧（@AlphaByPablo · 38s）](https://x.com/AlphaByPablo/status/2132366374760788215) |
| K45-137 | `method` | `en` | 14s | 9:16 | @meng_dagg695 | [Kling 4.5 多语种对白与短剧（@meng_dagg695 · 14s）](https://x.com/meng_dagg695/status/2132509822230863892) |
| K45-155 | `method` | `en` | 49s | 4:3 | @pika_labs | [Kling 4.5 多语种对白与短剧（@pika_labs · 49s）](https://x.com/pika_labs/status/2132585411763634629) |
| K45-160 | `method` | `en` | 12s | 16:9 | @drzubi01 | [Kling 4.5 多语种对白与短剧（@drzubi01 · 12s）](https://x.com/drzubi01/status/2132519123800432904) |
| K45-165 | `method` | `en` | 45s | 16:9 | @blackfalconsw | [Kling 4.5 多语种对白与短剧（@blackfalconsw · 45s）](https://x.com/blackfalconsw/status/2132513479961772082) |
| K45-166 | `method` | `en` | 51s | 16:9 | @openclipsai | [Kling 4.5 多语种对白与短剧（@openclipsai · 51s）](https://x.com/openclipsai/status/2132580285296546020) |
| K45-188 | `method` | `en` | 39s | 16:9 | @victorpfreitas | [Kling 4.5 多语种对白与短剧（@victorpfreitas · 39s）](https://x.com/victorpfreitas/status/2132510052766699946) |
| K45-189 | `method` | `en` | 20s | 16:9 | @LiamEtherson | [Kling 4.5 多语种对白与短剧（@LiamEtherson · 20s）](https://x.com/LiamEtherson/status/2132515310280257547) |
| K45-193 | `method` | `en` | 45s | 16:9 | @keren_studio | [Kling 4.5 多语种对白与短剧（@keren_studio · 45s）](https://x.com/keren_studio/status/2132582618864783814) |
| K45-238 | `excerpt` | `ja` | 45s | 9:16 | @seisei_ai_1st | [日区创作者 @seisei_ai_1st：多语种对白与短剧（45s）](https://x.com/seisei_ai_1st/status/2132296850141007900) |
| K45-242 | `excerpt` | `ja` | 45s | 16:9 | @masukarasulove | [日区创作者 @masukarasulove：多语种对白与短剧（45s）](https://x.com/masukarasulove/status/2132322489770631409) |
| K45-247 | `excerpt` | `en` | 45s | 4:3 | @MayorKingAI | [Kling 4.5 多语种对白与短剧（@MayorKingAI · 45s）](https://x.com/MayorKingAI/status/2132224524632658042) |
| K45-249 | `excerpt` | `ja` | 45s | 16:9 | @boke_ai | [日区创作者 @boke_ai：多语种对白与短剧（45s）](https://x.com/boke_ai/status/2132287912515662115) |
| K45-270 | `excerpt` | `en` | 15s | 16:9 | @AIwithWania | [Kling 4.5 多语种对白与短剧（@AIwithWania · 15s）](https://x.com/AIwithWania/status/2132506297849307406) |
| K45-287 | `excerpt` | `zh` | 310s | 21:9 | @xiaohu | [Kling 4.5（310s）](https://x.com/xiaohu/status/2131625593888452885) |
| K45-292 | `excerpt` | `en` | 12s | 16:9 | @john_my07 | [Kling 4.5 多语种对白与短剧（@john_my07 · 12s）](https://x.com/john_my07/status/2132507575845597536) |
| K45-310 | `excerpt` | `ja` | 45s | 16:9 | @jizomae | [日区创作者 @jizomae：多语种对白与短剧（45s）](https://x.com/jizomae/status/2132242687067832374) |
| K45-316 | `excerpt` | `en` | 15s | 16:9 | @Strength04_X | [Kling 4.5 多语种对白与短剧（@Strength04_X · 15s）](https://x.com/Strength04_X/status/2132511875715997741) |
| K45-322 | `excerpt` | `en` | 15s | 16:9 | @TaliaAariz | [Kling 4.5 多语种对白与短剧（@TaliaAariz · 15s）](https://x.com/TaliaAariz/status/2132509326648410191) |
| K45-325 | `excerpt` | `en` | 15s | 9:16 | @imMivra | [Kling 4.5 多语种对白与短剧（@imMivra · 15s）](https://x.com/imMivra/status/2132513309849247958) |
| K45-329 | `excerpt` | `en` | 63s | 16:9 | @Kling_ai | [Kling 4.5 多语种对白与短剧（@Kling_ai · 63s）](https://x.com/Kling_ai/status/2132520998549307525) |
| K45-335 | `excerpt` | `en` | 45s | 16:9 | @kraqvoid | [Kling 4.5 多语种对白与短剧（@kraqvoid · 45s）](https://x.com/kraqvoid/status/2131595703969583160) |
| K45-363 | `excerpt` | `en` | 30s | 16:9 | @BillyBoman_AI | [Kling 4.5 多语种对白与短剧（@BillyBoman_AI · 30s）](https://x.com/BillyBoman_AI/status/2131391249831846118) |
| K45-376 | `excerpt` | `en` | 45s | 16:9 | @BillyBoman_AI | [Kling 4.5 多语种对白与短剧（@BillyBoman_AI · 45s）](https://x.com/BillyBoman_AI/status/2131419641683534125) |
| K45-382 | `excerpt` | `en` | 45s | 21:9 | @ivnways | [Kling 4.5 多语种对白与短剧（@ivnways · 45s）](https://x.com/ivnways/status/2132502651413938526) |
| K45-406 | `excerpt` | `zh` | 45s | 3:4 | @mmlong8 | [Kling 4.5 @kling_ai（45s）](https://x.com/mmlong8/status/2131291660206432408) |
| K45-421 | `excerpt` | `en` | 45s | 16:9 | @BillyBoman_AI | [Kling 4.5 多语种对白与短剧（@BillyBoman_AI · 45s）](https://x.com/BillyBoman_AI/status/2131390771420950752) |
| K45-431 | `excerpt` | `en` | 20s | 16:9 | @Vivienn1145 | [Kling 4.5 多语种对白与短剧（@Vivienn1145 · 20s）](https://x.com/Vivienn1145/status/2132509867353182382) |
| K45-447 | `excerpt` | `zh` | 6s | 16:9 | @tuturetom | [Kling 4.5 OpenDesign（6s）](https://x.com/tuturetom/status/2132528509461635299) |
| K45-448 | `excerpt` | `es` | 101s | 16:9 | @jafivet | [Kling 4.5 多语种对白与短剧（@jafivet · 101s）](https://x.com/jafivet/status/2132447301675233290) |
| K45-449 | `excerpt` | `en` | 45s | 16:9 | @opener_ai | [Kling 4.5 多语种对白与短剧（@opener_ai · 45s）](https://x.com/opener_ai/status/2132500518140535006) |
| K45-452 | `excerpt` | `en` | 20s | 16:9 | @VictoriaBlddd | [Kling 4.5 多语种对白与短剧（@VictoriaBlddd · 20s）](https://x.com/VictoriaBlddd/status/2132511318888657338) |
| K45-458 | `excerpt` | `en` | 45s | 16:9 | @itamkio | [Kling 4.5 多语种对白与短剧（@itamkio · 45s）](https://x.com/itamkio/status/2131787516118515994) |
| K45-467 | `excerpt` | `en` | 45s | 16:9 | @MaxCasu | [Kling 4.5 多语种对白与短剧（@MaxCasu · 45s）](https://x.com/MaxCasu/status/2132571278041358471) |
| K45-503 | `excerpt` | `en` | 45s | 9:16 | @LuThe2nd | [Kling 4.5 多语种对白与短剧（@LuThe2nd · 45s）](https://x.com/LuThe2nd/status/2132577221768548633) |
| K45-506 | `excerpt` | `en` | 15s | 16:9 | @munzxsdv | [Kling 4.5 多语种对白与短剧（@munzxsdv · 15s）](https://x.com/munzxsdv/status/2132512313974677567) |
| K45-519 | `excerpt` | `en` | 15s | 16:9 | @MrsOliviA__ | [Kling 4.5 多语种对白与短剧（@MrsOliviA__ · 15s）](https://x.com/MrsOliviA__/status/2132514089964626021) |
| K45-522 | `excerpt` | `en` | 15s | 16:9 | @Aryankhan12_ | [Kling 4.5 多语种对白与短剧（@Aryankhan12_ · 15s）](https://x.com/Aryankhan12_/status/2132512416739086712) |
| K45-545 | `excerpt` | `en` | 18s | 16:9 | @Hwypanda | [Kling 4.5 多语种对白与短剧（@Hwypanda · 18s）](https://x.com/Hwypanda/status/2132516794737057841) |
| K45-547 | `excerpt` | `en` | 51s | 9:16 | @Grace490544 | [Kling 4.5 多语种对白与短剧（@Grace490544 · 51s）](https://x.com/Grace490544/status/2132583007009779864) |
| K45-549 | `excerpt` | `ja` | 26s | 16:9 | @aokidavid149029 | [日区创作者 @aokidavid149029：多语种对白与短剧（26s）](https://x.com/aokidavid149029/status/2132517309998915640) |
| K45-552 | `excerpt` | `en` | 45s | 16:9 | @lscape_ai | [Kling 4.5 多语种对白与短剧（@lscape_ai · 45s）](https://x.com/lscape_ai/status/2132521316045689142) |

### 商业广告与商品展示（69 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-001 | `original` | `en` | 30s | 1:1 | @axultan | [Kling 4.5 商业广告与商品展示（@axultan · 30s）](https://x.com/axultan/status/2132538020817711615) |
| K45-003 | `original` | `en` | 45s | 16:9 | @IamEmily2050 | [Kling 4.5 商业广告与商品展示（@IamEmily2050 · 45s）](https://x.com/IamEmily2050/status/2132223767879569417) |
| K45-008 | `original` | `en` | 45s | 16:9 | @YaseenK7212 | [Kling 4.5 商业广告与商品展示（@YaseenK7212 · 45s）](https://x.com/YaseenK7212/status/2132511396319404219) |
| K45-009 | `original` | `en` | 45s | 16:9 | @HeyZoyaKhan | [Kling 4.5 商业广告与商品展示（@HeyZoyaKhan · 45s）](https://x.com/HeyZoyaKhan/status/2131389333542449289) |
| K45-012 | `original` | `en` | 45s | 16:9 | @IamEmily2050 | [Kling 4.5 商业广告与商品展示（@IamEmily2050 · 45s）](https://x.com/IamEmily2050/status/2131397988937506943) |
| K45-017 | `original` | `en` | 44s | 16:9 | @n__deborah | [Kling 4.5 商业广告与商品展示（@n__deborah · 44s）](https://x.com/n__deborah/status/2132499637143732538) |
| K45-018 | `original` | `en` | 45s | 16:9 | @VermaAakash3 | [Kling 4.5 商业广告与商品展示（@VermaAakash3 · 45s）](https://x.com/VermaAakash3/status/2132439002951426152) |
| K45-020 | `original` | `en` | 45s | 16:9 | @GlitterPixely | [Kling 4.5 商业广告与商品展示（@GlitterPixely · 45s）](https://x.com/GlitterPixely/status/2132486054884122638) |
| K45-021 | `original` | `en` | 45s | 16:9 | @IamEmily2050 | [Kling 4.5 商业广告与商品展示（@IamEmily2050 · 45s）](https://x.com/IamEmily2050/status/2131738668889247793) |
| K45-024 | `original` | `en` | 30s | 1:1 | @aiIgnatius | [Kling 4.5 商业广告与商品展示（@aiIgnatius · 30s）](https://x.com/aiIgnatius/status/2131774813974696376) |
| K45-025 | `original` | `en` | 45s | 9:16 | @ozansihay | [Kling 4.5 商业广告与商品展示（@ozansihay · 45s）](https://x.com/ozansihay/status/2131635028056490172) |
| K45-037 | `original` | `en` | 45s | 16:9 | @plasm0 | [Kling 4.5 商业广告与商品展示（@plasm0 · 45s）](https://x.com/plasm0/status/2132137848446804431) |
| K45-039 | `original` | `ja` | 45s | 16:9 | @kraqvoid | [日区创作者 @kraqvoid：商业广告与商品展示（45s）](https://x.com/kraqvoid/status/2131290559100920036) |
| K45-047 | `original` | `en` | 45s | 16:9 | @minchoi | [Kling 4.5 商业广告与商品展示（@minchoi · 45s）](https://x.com/minchoi/status/2132517559983276157) |
| K45-052 | `original` | `en` | 45s | 21:9 | @Aura_lixx | [Kling 4.5 商业广告与商品展示（@Aura_lixx · 45s）](https://x.com/Aura_lixx/status/2132514310907977910) |
| K45-054 | `original` | `en` | 45s | 3:4 | @Shinebynous | [Kling 4.5 商业广告与商品展示（@Shinebynous · 45s）](https://x.com/Shinebynous/status/2131506685080486106) |
| K45-057 | `original` | `en` | 45s | 16:9 | @steftranquillin | [Kling 4.5 商业广告与商品展示（@steftranquillin · 45s）](https://x.com/steftranquillin/status/2131425184020099537) |
| K45-060 | `original` | `ja` | 30s | 1:1 | @tanabe_fragm | [日区创作者 @tanabe_fragm：商业广告与商品展示（30s）](https://x.com/tanabe_fragm/status/2131698571703730203) |
| K45-069 | `original` | `en` | 45s | 16:9 | @Goodmanprotocol | [Kling 4.5 商业广告与商品展示（@Goodmanprotocol · 45s）](https://x.com/Goodmanprotocol/status/2132544359795146935) |
| K45-070 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [日区创作者 @not_fukuda：商业广告与商品展示（45s）](https://x.com/not_fukuda/status/2132037800031838630) |
| K45-075 | `original` | `zh` | 45s | 3:4 | @OLDPANN | [Kling 4.5（45s）](https://x.com/OLDPANN/status/2131320189375627514) |
| K45-080 | `original` | `en` | 45s | 1:1 | @growthjmz | [Kling 4.5 商业广告与商品展示（@growthjmz · 45s）](https://x.com/growthjmz/status/2132522411799036290) |
| K45-085 | `original` | `ja` | 45s | 16:9 | @akiyoshisan | [日区创作者 @akiyoshisan：商业广告与商品展示（45s）](https://x.com/akiyoshisan/status/2132401960242516136) |
| K45-089 | `original` | `en` | 45s | 16:9 | @DataChaz | [Kling 4.5 商业广告与商品展示（@DataChaz · 45s）](https://x.com/DataChaz/status/2132573634372006237) |
| K45-094 | `original` | `en` | 15s | 4:3 | @heyitskevinai | [Kling 4.5 商业广告与商品展示（@heyitskevinai · 15s）](https://x.com/heyitskevinai/status/2132504916359102539) |
| K45-095 | `original` | `pt` | 36s | 16:9 | @kairogen_ai | [Kling 4.5 商业广告与商品展示（@kairogen_ai · 36s）](https://x.com/kairogen_ai/status/2132574179333419468) |
| K45-097 | `original` | `en` | 45s | 16:9 | @Tec_Ethan | [Kling 4.5 商业广告与商品展示（@Tec_Ethan · 45s）](https://x.com/Tec_Ethan/status/2132517278357037104) |
| K45-100 | `original` | `zh` | 211s | 9:16 | @aigewu | [Kling 4.5 商业广告与商品展示实测（211s）](https://x.com/aigewu/status/2131543497035653360) |
| K45-103 | `original` | `ja` | 45s | 16:9 | @not_fukuda | [日区创作者 @not_fukuda：商业广告与商品展示（45s）](https://x.com/not_fukuda/status/2131712699348234246) |
| K45-112 | `original` | `en` | 45s | 16:9 | @ahmetmertugrul | [Kling 4.5 商业广告与商品展示（@ahmetmertugrul · 45s）](https://x.com/ahmetmertugrul/status/2132531954213921013) |
| K45-113 | `original` | `en` | 45s | 16:9 | @Irvan_Br | [Kling 4.5 商业广告与商品展示（@Irvan_Br · 45s）](https://x.com/Irvan_Br/status/2132519797183373667) |
| K45-114 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [日区创作者 @not_fukuda：商业广告与商品展示（45s）](https://x.com/not_fukuda/status/2132518057340002592) |
| K45-126 | `method` | `en` | 15s | 16:9 | @dftyuon | [Kling 4.5 商业广告与商品展示（@dftyuon · 15s）](https://x.com/dftyuon/status/2132503749881139389) |
| K45-158 | `method` | `en` | 45s | 16:9 | @eva_morgan_ai | [Kling 4.5 商业广告与商品展示（@eva_morgan_ai · 45s）](https://x.com/eva_morgan_ai/status/2132507222060229073) |
| K45-161 | `method` | `en` | 15s | 16:9 | @PocketScreenAI | [Kling 4.5 商业广告与商品展示（@PocketScreenAI · 15s）](https://x.com/PocketScreenAI/status/2131818490566996196) |
| K45-176 | `method` | `zh` | 45s | 16:9 | @derek_wall90176 | [4.5 Preview480P（45s）](https://x.com/derek_wall90176/status/2131429545807126750) |
| K45-177 | `method` | `en` | 45s | 16:9 | @maxjean__ | [Kling 4.5 商业广告与商品展示（@maxjean__ · 45s）](https://x.com/maxjean__/status/2132513363091476708) |
| K45-179 | `method` | `zh` | 45s | 16:9 | @Nutllwhy | [Tapnow4.5RATATA451080p（45s）](https://x.com/Nutllwhy/status/2132548687339704538) |
| K45-181 | `method` | `zh` | 45s | 16:9 | @Nutllwhy | [4.545……（45s）](https://x.com/Nutllwhy/status/2132554534027452583) |
| K45-206 | `excerpt` | `en` | 35s | 1:1 | @qavhel | [Kling 4.5 商业广告与商品展示（@qavhel · 35s）](https://x.com/qavhel/status/2132540001959501993) |
| K45-211 | `excerpt` | `en` | 30s | 16:9 | @atulkumarzz | [Kling 4.5 商业广告与商品展示（@atulkumarzz · 30s）](https://x.com/atulkumarzz/status/2131725515145060701) |
| K45-214 | `excerpt` | `en` | 42s | 16:9 | @xmliisu | [Kling 4.5 商业广告与商品展示（@xmliisu · 42s）](https://x.com/xmliisu/status/2131797976766963834) |
| K45-215 | `excerpt` | `en` | 40s | 16:9 | @Agonyframe | [Kling 4.5 商业广告与商品展示（@Agonyframe · 40s）](https://x.com/Agonyframe/status/2132524307993804834) |
| K45-245 | `excerpt` | `en` | 45s | 16:9 | @AIwithkhan | [Kling 4.5 商业广告与商品展示（@AIwithkhan · 45s）](https://x.com/AIwithkhan/status/2132463366933209200) |
| K45-279 | `excerpt` | `en` | 45s | 16:9 | @LudovicCreator | [Kling 4.5 商业广告与商品展示（@LudovicCreator · 45s）](https://x.com/LudovicCreator/status/2132188893336183266) |
| K45-283 | `excerpt` | `en` | 45s | 16:9 | @ozansihay | [Kling 4.5 商业广告与商品展示（@ozansihay · 45s）](https://x.com/ozansihay/status/2132551658794074185) |
| K45-314 | `excerpt` | `en` | 30s | 16:9 | @Ryorugg | [Kling 4.5 商业广告与商品展示（@Ryorugg · 30s）](https://x.com/Ryorugg/status/2132580162466124087) |
| K45-318 | `excerpt` | `en` | 22s | 1:1 | @starmexxx | [Kling 4.5 商业广告与商品展示（@starmexxx · 22s）](https://x.com/starmexxx/status/2132573230858719489) |
| K45-345 | `excerpt` | `en` | 15s | 9:16 | @ismanewells | [Kling 4.5 商业广告与商品展示（@ismanewells · 15s）](https://x.com/ismanewells/status/2132578010704286010) |
| K45-362 | `excerpt` | `ja` | 62s | 9:16 | @akiyoshisan | [日区创作者 @akiyoshisan：商业广告与商品展示（62s）](https://x.com/akiyoshisan/status/2131960762503762295) |
| K45-364 | `excerpt` | `en` | 45s | 16:9 | @JohnnyWang8802 | [Kling 4.5 商业广告与商品展示（@JohnnyWang8802 · 45s）](https://x.com/JohnnyWang8802/status/2131713673182040396) |
| K45-365 | `excerpt` | `en` | 16s | 1:1 | @sammy_capital | [Kling 4.5 商业广告与商品展示（@sammy_capital · 16s）](https://x.com/sammy_capital/status/2132574369230553560) |
| K45-367 | `excerpt` | `en` | 29s | 16:9 | @0xcarlisle | [Kling 4.5 商业广告与商品展示（@0xcarlisle · 29s）](https://x.com/0xcarlisle/status/2132581920781312215) |
| K45-370 | `excerpt` | `en` | 15s | 1:1 | @0xKapri | [Kling 4.5 商业广告与商品展示（@0xKapri · 15s）](https://x.com/0xKapri/status/2132579984736768136) |
| K45-371 | `excerpt` | `en` | 30s | 1:1 | @gnzzalo_ | [Kling 4.5 商业广告与商品展示（@gnzzalo_ · 30s）](https://x.com/gnzzalo_/status/2132519728002240706) |
| K45-375 | `excerpt` | `en` | 30s | 1:1 | @robrtcode | [Kling 4.5 商业广告与商品展示（@robrtcode · 30s）](https://x.com/robrtcode/status/2132518418935132510) |
| K45-381 | `excerpt` | `en` | 15s | 21:9 | @theSosiKevin | [Kling 4.5 商业广告与商品展示（@theSosiKevin · 15s）](https://x.com/theSosiKevin/status/2132583262463881306) |
| K45-407 | `excerpt` | `en` | 30s | 1:1 | @nrqa__ | [Kling 4.5 商业广告与商品展示（@nrqa__ · 30s）](https://x.com/nrqa__/status/2132518032576758163) |
| K45-426 | `excerpt` | `en` | 45s | 1:1 | @ronixtec | [Kling 4.5 商业广告与商品展示（@ronixtec · 45s）](https://x.com/ronixtec/status/2132580765951304185) |
| K45-439 | `excerpt` | `en` | 30s | 9:16 | @Jenny_MommaLion | [Kling 4.5 商业广告与商品展示（@Jenny_MommaLion · 30s）](https://x.com/Jenny_MommaLion/status/2132574166037721461) |
| K45-481 | `excerpt` | `en` | 45s | 16:9 | @timmyversal | [Kling 4.5 商业广告与商品展示（@timmyversal · 45s）](https://x.com/timmyversal/status/2132555205023760467) |
| K45-482 | `excerpt` | `en` | 12s | 9:16 | @jizomae | [Kling 4.5 商业广告与商品展示（@jizomae · 12s）](https://x.com/jizomae/status/2132578856439800181) |
| K45-485 | `excerpt` | `en` | 45s | 1:1 | @crea_dei | [Kling 4.5 商业广告与商品展示（@crea_dei · 45s）](https://x.com/crea_dei/status/2132573181668098322) |
| K45-491 | `excerpt` | `en` | 45s | 16:9 | @BestAIGamesX | [Kling 4.5 商业广告与商品展示（@BestAIGamesX · 45s）](https://x.com/BestAIGamesX/status/2132509167420371439) |
| K45-499 | `excerpt` | `en` | 45s | 16:9 | @Lets_Jessi | [Kling 4.5 商业广告与商品展示（@Lets_Jessi · 45s）](https://x.com/Lets_Jessi/status/2132498185742594466) |
| K45-525 | `excerpt` | `en` | 12s | 1:1 | @clayul | [Kling 4.5 商业广告与商品展示（@clayul · 12s）](https://x.com/clayul/status/2132521233115672941) |
| K45-528 | `excerpt` | `en` | 45s | 16:9 | @bellaiwmvt | [Kling 4.5 商业广告与商品展示（@bellaiwmvt · 45s）](https://x.com/bellaiwmvt/status/2132578623836365066) |
| K45-529 | `excerpt` | `en` | 15s | 21:9 | @gridzzle | [Kling 4.5 商业广告与商品展示（@gridzzle · 15s）](https://x.com/gridzzle/status/2132584440824205604) |
| K45-534 | `excerpt` | `en` | 12s | 1:1 | @Marko_Poly | [Kling 4.5 商业广告与商品展示（@Marko_Poly · 12s）](https://x.com/Marko_Poly/status/2132521213205377062) |

### 图生视频与首尾帧控制（165 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-002 | `original` | `en` | 45s | 16:9 | @miilesus | [Kling 4.5 图生视频与首尾帧实测（@miilesus · 45s）](https://x.com/miilesus/status/2131785424183996543) |
| K45-007 | `original` | `ja` | 60s | 3:4 | @wtry1102 | [日区创作者 @wtry1102：图生视频与首尾帧实测（60s）](https://x.com/wtry1102/status/2132395163838541876) |
| K45-014 | `original` | `en` | 24s | 1:1 | @sulfursz | [Kling 4.5 图生视频与首尾帧实测（@sulfursz · 24s）](https://x.com/sulfursz/status/2132538983020409120) |
| K45-015 | `original` | `ja` | 45s | 16:9 | @IntLab0000 | [日区创作者 @IntLab0000：图生视频与首尾帧实测（45s）](https://x.com/IntLab0000/status/2132209683473784872) |
| K45-016 | `original` | `ja` | 45s | 16:9 | @VRGSKtaQwz7ECBb | [日区创作者 @VRGSKtaQwz7ECBb：图生视频与首尾帧实测（45s）](https://x.com/VRGSKtaQwz7ECBb/status/2131922105113727141) |
| K45-019 | `original` | `ja` | 41s | 16:9 | @studio_oneroom | [日区创作者 @studio_oneroom：图生视频与首尾帧实测（41s）](https://x.com/studio_oneroom/status/2131594380238623141) |
| K45-028 | `original` | `zh` | 16s | 1:1 | @CuiMao | [Kling 4.5 图生视频与首尾帧实测实测（16s）](https://x.com/CuiMao/status/2132569283519742094) |
| K45-032 | `original` | `ja` | 102s | 16:9 | @wtry1102 | [日区创作者 @wtry1102：图生视频与首尾帧实测（102s）](https://x.com/wtry1102/status/2131905596303810816) |
| K45-033 | `original` | `en` | 29s | 4:3 | @neviannn | [Kling 4.5 图生视频与首尾帧实测（@neviannn · 29s）](https://x.com/neviannn/status/2132558285769150746) |
| K45-034 | `original` | `en` | 45s | 9:16 | @JohnnyWang8802 | [Kling 4.5 图生视频与首尾帧实测（@JohnnyWang8802 · 45s）](https://x.com/JohnnyWang8802/status/2131514529595179445) |
| K45-036 | `original` | `ja` | 46s | 16:9 | @yuuuki_ai | [日区创作者 @yuuuki_ai：图生视频与首尾帧实测（46s）](https://x.com/yuuuki_ai/status/2132449544701186158) |
| K45-040 | `original` | `ja` | 45s | 16:9 | @neco1751662 | [日区创作者 @neco1751662：图生视频与首尾帧实测（45s）](https://x.com/neco1751662/status/2131544167985856896) |
| K45-041 | `original` | `en` | 45s | 16:9 | @ClaraOnAI | [Kling 4.5 图生视频与首尾帧实测（@ClaraOnAI · 45s）](https://x.com/ClaraOnAI/status/2132000528095916095) |
| K45-049 | `original` | `ja` | 45s | 16:9 | @333mic999 | [日区创作者 @333mic999：图生视频与首尾帧实测（45s）](https://x.com/333mic999/status/2132045591496782287) |
| K45-050 | `original` | `ja` | 45s | 16:9 | @ICO_AIvideo | [日区创作者 @ICO_AIvideo：图生视频与首尾帧实测（45s）](https://x.com/ICO_AIvideo/status/2132500078338416964) |
| K45-051 | `original` | `ja` | 30s | 9:16 | @ai_mitosan | [日区创作者 @ai_mitosan：图生视频与首尾帧实测（30s）](https://x.com/ai_mitosan/status/2132013671597621678) |
| K45-061 | `original` | `en` | 60s | 21:9 | @TapNow_AI | [Kling 4.5 图生视频与首尾帧实测（@TapNow_AI · 60s）](https://x.com/TapNow_AI/status/2132502138848780772) |
| K45-063 | `original` | `ja` | 45s | 16:9 | @nanat_anna | [日区创作者 @nanat_anna：图生视频与首尾帧实测（45s）](https://x.com/nanat_anna/status/2132428749169987803) |
| K45-071 | `original` | `ja` | 85s | 16:9 | @TechTalkNAVI | [日区创作者 @TechTalkNAVI：图生视频与首尾帧实测（85s）](https://x.com/TechTalkNAVI/status/2131339040901472663) |
| K45-072 | `original` | `en` | 15s | 9:16 | @ethanorbe | [Kling 4.5 图生视频与首尾帧实测（@ethanorbe · 15s）](https://x.com/ethanorbe/status/2132577705317060823) |
| K45-083 | `original` | `ja` | 69s | 16:9 | @akiyoshisan | [日区创作者 @akiyoshisan：图生视频与首尾帧实测（69s）](https://x.com/akiyoshisan/status/2131357027209445542) |
| K45-084 | `original` | `ja` | 78s | 9:16 | @akiyoshisan | [日区创作者 @akiyoshisan：图生视频与首尾帧实测（78s）](https://x.com/akiyoshisan/status/2131599862621999368) |
| K45-086 | `original` | `ja` | 44s | 16:9 | @makeryinc | [日区创作者 @makeryinc：图生视频与首尾帧实测（44s）](https://x.com/makeryinc/status/2132412585450627299) |
| K45-088 | `original` | `ja` | 45s | 16:9 | @wtry1102 | [日区创作者 @wtry1102：图生视频与首尾帧实测（45s）](https://x.com/wtry1102/status/2131698537620713853) |
| K45-092 | `original` | `ja` | 45s | 9:16 | @SLT_OFFICIAL_JP | [日区创作者 @SLT_OFFICIAL_JP：图生视频与首尾帧实测（45s）](https://x.com/SLT_OFFICIAL_JP/status/2131957940454408210) |
| K45-102 | `original` | `ja` | 35s | 1:1 | @SLT_OFFICIAL_JP | [日区创作者 @SLT_OFFICIAL_JP：图生视频与首尾帧实测（35s）](https://x.com/SLT_OFFICIAL_JP/status/2132367543390351774) |
| K45-104 | `original` | `en` | 45s | 16:9 | @WanderingC76 | [Kling 4.5 图生视频与首尾帧实测（@WanderingC76 · 45s）](https://x.com/WanderingC76/status/2132107291407360241) |
| K45-106 | `original` | `en` | 45s | 16:9 | @MartinSzerment | [Kling 4.5 图生视频与首尾帧实测（@MartinSzerment · 45s）](https://x.com/MartinSzerment/status/2132490122708787336) |
| K45-109 | `original` | `zh` | 45s | 16:9 | @hbzanclub | [Kling 4.5 early access（45s）](https://x.com/hbzanclub/status/2132370000564584808) |
| K45-110 | `original` | `en` | 34s | 16:9 | @CurieuxExplorer | [Kling 4.5 图生视频与首尾帧实测（@CurieuxExplorer · 34s）](https://x.com/CurieuxExplorer/status/2132582651844346200) |
| K45-111 | `original` | `en` | 45s | 1:1 | @artimindArt | [Kling 4.5 图生视频与首尾帧实测（@artimindArt · 45s）](https://x.com/artimindArt/status/2132574906759909530) |
| K45-116 | `original` | `en` | 25s | 16:9 | @ForAllaNov | [Kling 4.5 图生视频与首尾帧实测（@ForAllaNov · 25s）](https://x.com/ForAllaNov/status/2132488530177986695) |
| K45-117 | `method` | `ja` | 45s | 16:9 | @akuai33 | [日区创作者 @akuai33：图生视频与首尾帧实测（45s）](https://x.com/akuai33/status/2132032184437637246) |
| K45-119 | `method` | `ja` | 30s | 16:9 | @studio_oneroom | [日区创作者 @studio_oneroom：图生视频与首尾帧实测（30s）](https://x.com/studio_oneroom/status/2132265824295756112) |
| K45-121 | `method` | `ja` | 30s | 16:9 | @studio_oneroom | [日区创作者 @studio_oneroom：图生视频与首尾帧实测（30s）](https://x.com/studio_oneroom/status/2131910919844479285) |
| K45-123 | `method` | `en` | 37s | 1:1 | @D_studioproject | [Kling 4.5 图生视频与首尾帧实测（@D_studioproject · 37s）](https://x.com/D_studioproject/status/2132509219450765490) |
| K45-128 | `method` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：图生视频与首尾帧实测（45s）](https://x.com/Ryuki_Yano/status/2132435655686869422) |
| K45-132 | `method` | `en` | 45s | 21:9 | @PocketScreenAI | [Kling 4.5 图生视频与首尾帧实测（@PocketScreenAI · 45s）](https://x.com/PocketScreenAI/status/2132491099260489867) |
| K45-139 | `method` | `ja` | 55s | 16:9 | @KEETY2591756 | [日区创作者 @KEETY2591756：图生视频与首尾帧实测（55s）](https://x.com/KEETY2591756/status/2132206536638533999) |
| K45-140 | `method` | `ja` | 50s | 16:9 | @boke_ai | [日区创作者 @boke_ai：图生视频与首尾帧实测（50s）](https://x.com/boke_ai/status/2132447785152917518) |
| K45-142 | `method` | `ja` | 45s | 16:9 | @h64g_ | [日区创作者 @h64g_：图生视频与首尾帧实测（45s）](https://x.com/h64g_/status/2131305945875759151) |
| K45-147 | `method` | `ja` | 45s | 16:9 | @ai_nove | [日区创作者 @ai_nove：图生视频与首尾帧实测（45s）](https://x.com/ai_nove/status/2132534393541697935) |
| K45-148 | `method` | `ja` | 45s | 16:9 | @os_shim | [日区创作者 @os_shim：图生视频与首尾帧实测（45s）](https://x.com/os_shim/status/2131281035514310771) |
| K45-154 | `method` | `en` | 30s | 9:16 | @garlotic | [Kling 4.5 图生视频与首尾帧实测（@garlotic · 30s）](https://x.com/garlotic/status/2132545184030425293) |
| K45-162 | `method` | `ja` | 45s | 16:9 | @yarakashiyama_ | [日区创作者 @yarakashiyama_：图生视频与首尾帧实测（45s）](https://x.com/yarakashiyama_/status/2132578967760826493) |
| K45-164 | `method` | `zh` | 45s | 1:1 | @derek_wall90176 | [4.5 preview 45480P“”（45s）](https://x.com/derek_wall90176/status/2131259526561325362) |
| K45-169 | `method` | `en` | 20s | 21:9 | @GLOBALCENTER14 | [Kling 4.5 图生视频与首尾帧实测（@GLOBALCENTER14 · 20s）](https://x.com/GLOBALCENTER14/status/2132528572434653549) |
| K45-170 | `method` | `ja` | 64s | 16:9 | @RockzAiLab | [日区创作者 @RockzAiLab：图生视频与首尾帧实测（64s）](https://x.com/RockzAiLab/status/2132564503888044247) |
| K45-173 | `method` | `ja` | 45s | 9:16 | @kapiaijp | [日区创作者 @kapiaijp：图生视频与首尾帧实测（45s）](https://x.com/kapiaijp/status/2131589088213873054) |
| K45-178 | `method` | `en` | 6s | 16:9 | @OpenDesignDevs | [Kling 4.5 图生视频与首尾帧实测（@OpenDesignDevs · 6s）](https://x.com/OpenDesignDevs/status/2132529037063159884) |
| K45-180 | `method` | `en` | 45s | 16:9 | @jojoosol | [Kling 4.5 图生视频与首尾帧实测（@jojoosol · 45s）](https://x.com/jojoosol/status/2132553033146065036) |
| K45-182 | `method` | `ja` | 30s | 16:9 | @SLT_OFFICIAL_JP | [日区创作者 @SLT_OFFICIAL_JP：图生视频与首尾帧实测（30s）](https://x.com/SLT_OFFICIAL_JP/status/2132305752748679360) |
| K45-184 | `method` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [日区创作者 @CHIBIKURO_QnQ：图生视频与首尾帧实测（15s）](https://x.com/CHIBIKURO_QnQ/status/2132584344699228197) |
| K45-190 | `method` | `en` | 45s | 1:1 | @artimindArt | [Kling 4.5 图生视频与首尾帧实测（@artimindArt · 45s）](https://x.com/artimindArt/status/2132582917154963639) |
| K45-191 | `method` | `en` | 36s | 16:9 | @jojoosol | [Kling 4.5 图生视频与首尾帧实测（@jojoosol · 36s）](https://x.com/jojoosol/status/2132581354638643409) |
| K45-196 | `method` | `en` | 45s | 16:9 | @1stLight_Ai | [Kling 4.5 图生视频与首尾帧实测（@1stLight_Ai · 45s）](https://x.com/1stLight_Ai/status/2132584500911882517) |
| K45-205 | `excerpt` | `ja` | 45s | 16:9 | @aiehon_aya | [日区创作者 @aiehon_aya：图生视频与首尾帧实测（45s）](https://x.com/aiehon_aya/status/2132022689724579897) |
| K45-207 | `excerpt` | `en` | 25s | 1:1 | @madmadhere | [Kling 4.5 图生视频与首尾帧实测（@madmadhere · 25s）](https://x.com/madmadhere/status/2132493513162182793) |
| K45-219 | `excerpt` | `tr` | 45s | 16:9 | @ozansihay | [Kling 4.5 图生视频与首尾帧实测（@ozansihay · 45s）](https://x.com/ozansihay/status/2131491657639956927) |
| K45-232 | `excerpt` | `ja` | 45s | 16:9 | @boke_ai | [日区创作者 @boke_ai：图生视频与首尾帧实测（45s）](https://x.com/boke_ai/status/2131361898549633480) |
| K45-235 | `excerpt` | `ja` | 18s | 3:4 | @IntLab0000 | [日区创作者 @IntLab0000：图生视频与首尾帧实测（18s）](https://x.com/IntLab0000/status/2131319489405018184) |
| K45-236 | `excerpt` | `en` | 25s | 1:1 | @Omaofweb3 | [Kling 4.5 图生视频与首尾帧实测（@Omaofweb3 · 25s）](https://x.com/Omaofweb3/status/2132585580663919057) |
| K45-241 | `excerpt` | `ja` | 45s | 16:9 | @ABCkenji | [日区创作者 @ABCkenji：图生视频与首尾帧实测（45s）](https://x.com/ABCkenji/status/2132070398510699000) |
| K45-243 | `excerpt` | `ja` | 44s | 16:9 | @mi7_crypto | [日区创作者 @mi7_crypto：图生视频与首尾帧实测（44s）](https://x.com/mi7_crypto/status/2132248313370230797) |
| K45-246 | `excerpt` | `ja` | 66s | 3:4 | @IntLab0000 | [日区创作者 @IntLab0000：图生视频与首尾帧实测（66s）](https://x.com/IntLab0000/status/2131494859966157072) |
| K45-250 | `excerpt` | `en` | 33s | 16:9 | @jerrod_lew | [Kling 4.5 图生视频与首尾帧实测（@jerrod_lew · 33s）](https://x.com/jerrod_lew/status/2131492523864683001) |
| K45-251 | `excerpt` | `en` | 20s | 1:1 | @0xRhinoX | [Kling 4.5 图生视频与首尾帧实测（@0xRhinoX · 20s）](https://x.com/0xRhinoX/status/2132511152617775115) |
| K45-253 | `excerpt` | `ja` | 45s | 16:9 | @studio_oneroom | [日区创作者 @studio_oneroom：图生视频与首尾帧实测（45s）](https://x.com/studio_oneroom/status/2131734090449916152) |
| K45-255 | `excerpt` | `en` | 20s | 1:1 | @0xOrionVega | [Kling 4.5 图生视频与首尾帧实测（@0xOrionVega · 20s）](https://x.com/0xOrionVega/status/2132512990993797475) |
| K45-258 | `excerpt` | `ja` | 45s | 21:9 | @towya_aillust | [日区创作者 @towya_aillust：图生视频与首尾帧实测（45s）](https://x.com/towya_aillust/status/2131335251310121240) |
| K45-261 | `excerpt` | `ja` | 45s | 9:16 | @punkuma_ai | [日区创作者 @punkuma_ai：图生视频与首尾帧实测（45s）](https://x.com/punkuma_ai/status/2132355167332769860) |
| K45-265 | `excerpt` | `zh` | 45s | 16:9 | @anglina0514 | [Kling 4.5 图生视频与首尾帧实测实测（45s）](https://x.com/anglina0514/status/2132398739734356076) |
| K45-267 | `excerpt` | `ja` | 45s | 16:9 | @towya_aillust | [日区创作者 @towya_aillust：图生视频与首尾帧实测（45s）](https://x.com/towya_aillust/status/2131318867758825869) |
| K45-268 | `excerpt` | `en` | 45s | 16:9 | @ChrisGwinnLA | [Kling 4.5 图生视频与首尾帧实测（@ChrisGwinnLA · 45s）](https://x.com/ChrisGwinnLA/status/2131795993519939658) |
| K45-271 | `excerpt` | `ja` | 45s | 16:9 | @ai_animer | [日区创作者 @ai_animer：图生视频与首尾帧实测（45s）](https://x.com/ai_animer/status/2132337785923346558) |
| K45-273 | `excerpt` | `ja` | 57s | 3:4 | @seiiiiiiiiiiru | [日区创作者 @seiiiiiiiiiiru：图生视频与首尾帧实测（57s）](https://x.com/seiiiiiiiiiiru/status/2132492359388811564) |
| K45-275 | `excerpt` | `en` | 22s | 1:1 | @alextalksai | [Kling 4.5 图生视频与首尾帧实测（@alextalksai · 22s）](https://x.com/alextalksai/status/2132566868363776301) |
| K45-277 | `excerpt` | `en` | 45s | 9:16 | @Noor_ul_ain43 | [Kling 4.5 图生视频与首尾帧实测（@Noor_ul_ain43 · 45s）](https://x.com/Noor_ul_ain43/status/2131744930301432105) |
| K45-286 | `excerpt` | `ja` | 41s | 16:9 | @DeepForest_Inc | [日区创作者 @DeepForest_Inc：图生视频与首尾帧实测（41s）](https://x.com/DeepForest_Inc/status/2132217422669300224) |
| K45-290 | `excerpt` | `ja` | 30s | 16:9 | @hiromi_sound | [日区创作者 @hiromi_sound：图生视频与首尾帧实测（30s）](https://x.com/hiromi_sound/status/2132474192562094302) |
| K45-293 | `excerpt` | `en` | 45s | 1:1 | @charlenehtz | [Kling 4.5 图生视频与首尾帧实测（@charlenehtz · 45s）](https://x.com/charlenehtz/status/2132513931407065197) |
| K45-295 | `excerpt` | `ja` | 45s | 9:16 | @seisei_ai_1st | [日区创作者 @seisei_ai_1st：图生视频与首尾帧实测（45s）](https://x.com/seisei_ai_1st/status/2132400354734317575) |
| K45-305 | `excerpt` | `ja` | 45s | 16:9 | @hiromi_sound | [日区创作者 @hiromi_sound：图生视频与首尾帧实测（45s）](https://x.com/hiromi_sound/status/2132445080174907503) |
| K45-309 | `excerpt` | `en` | 30s | 16:9 | @opener_ai | [Kling 4.5 图生视频与首尾帧实测（@opener_ai · 30s）](https://x.com/opener_ai/status/2132013361030103531) |
| K45-317 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：图生视频与首尾帧实测（45s）](https://x.com/Ryuki_Yano/status/2132350809811882124) |
| K45-319 | `excerpt` | `en` | 30s | 1:1 | @naldzyul | [Kling 4.5 图生视频与首尾帧实测（@naldzyul · 30s）](https://x.com/naldzyul/status/2132517041269875128) |
| K45-321 | `excerpt` | `ja` | 45s | 16:9 | @IntLab0000 | [日区创作者 @IntLab0000：图生视频与首尾帧实测（45s）](https://x.com/IntLab0000/status/2132512632410431659) |
| K45-324 | `excerpt` | `en` | 33s | 1:1 | @leilamakes | [Kling 4.5 图生视频与首尾帧实测（@leilamakes · 33s）](https://x.com/leilamakes/status/2132521910009237640) |
| K45-327 | `excerpt` | `en` | 30s | 1:1 | @deanwperkins | [Kling 4.5 图生视频与首尾帧实测（@deanwperkins · 30s）](https://x.com/deanwperkins/status/2132519964590678322) |
| K45-330 | `excerpt` | `en` | 30s | 1:1 | @saidstetic | [Kling 4.5 图生视频与首尾帧实测（@saidstetic · 30s）](https://x.com/saidstetic/status/2132578295837303174) |
| K45-331 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：图生视频与首尾帧实测（46s）](https://x.com/FalconG_J/status/2131740563082977762) |
| K45-341 | `excerpt` | `en` | 44s | 16:9 | @YapayZekaSerisi | [Kling 4.5 图生视频与首尾帧实测（@YapayZekaSerisi · 44s）](https://x.com/YapayZekaSerisi/status/2132564960748433773) |
| K45-342 | `excerpt` | `ja` | 41s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：图生视频与首尾帧实测（41s）](https://x.com/FalconG_J/status/2131953012046446854) |
| K45-351 | `excerpt` | `en` | 44s | 16:9 | @andresvandal | [Kling 4.5 图生视频与首尾帧实测（@andresvandal · 44s）](https://x.com/andresvandal/status/2132574801764155660) |
| K45-353 | `excerpt` | `en` | 20s | 1:1 | @wandermist | [Kling 4.5 图生视频与首尾帧实测（@wandermist · 20s）](https://x.com/wandermist/status/2132584862657736997) |
| K45-355 | `excerpt` | `ja` | 45s | 16:9 | @DiDiDi0045 | [日区创作者 @DiDiDi0045：图生视频与首尾帧实测（45s）](https://x.com/DiDiDi0045/status/2132428111757402141) |
| K45-356 | `excerpt` | `ja` | 45s | 16:9 | @ai_Tyler_no_bu | [日区创作者 @ai_Tyler_no_bu：图生视频与首尾帧实测（45s）](https://x.com/ai_Tyler_no_bu/status/2132406953318265139) |
| K45-358 | `excerpt` | `en` | 30s | 16:9 | @Mechanismo0 | [Kling 4.5 图生视频与首尾帧实测（@Mechanismo0 · 30s）](https://x.com/Mechanismo0/status/2132579221230715042) |
| K45-359 | `excerpt` | `ja` | 43s | 16:9 | @ryo05m | [日区创作者 @ryo05m：图生视频与首尾帧实测（43s）](https://x.com/ryo05m/status/2132319901083914476) |
| K45-366 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：图生视频与首尾帧实测（46s）](https://x.com/FalconG_J/status/2132228405408280614) |
| K45-368 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：图生视频与首尾帧实测（46s）](https://x.com/FalconG_J/status/2132091144796557511) |
| K45-372 | `excerpt` | `ja` | 45s | 16:9 | @h64g_ | [日区创作者 @h64g_：图生视频与首尾帧实测（45s）](https://x.com/h64g_/status/2131585686700798318) |
| K45-374 | `excerpt` | `ja` | 35s | 1:1 | @sarasara_aiart | [日区创作者 @sarasara_aiart：图生视频与首尾帧实测（35s）](https://x.com/sarasara_aiart/status/2132520069792186865) |
| K45-377 | `excerpt` | `zh` | 37s | 16:9 | @joshesye | [Kling 4.5 图生视频与首尾帧实测实测（37s）](https://x.com/joshesye/status/2132514495331520601) |
| K45-379 | `excerpt` | `en` | 45s | 1:1 | @aripratama293 | [Kling 4.5 图生视频与首尾帧实测（@aripratama293 · 45s）](https://x.com/aripratama293/status/2132581285222867015) |
| K45-380 | `excerpt` | `en` | 45s | 1:1 | @arceyul | [Kling 4.5 图生视频与首尾帧实测（@arceyul · 45s）](https://x.com/arceyul/status/2132513905247244480) |
| K45-384 | `excerpt` | `zh` | 29s | 1:1 | @laizhi2001 | [Kling 4.5 图生视频与首尾帧实测实测（29s）](https://x.com/laizhi2001/status/2132498545714532482) |
| K45-386 | `excerpt` | `en` | 45s | 16:9 | @VxRender | [Kling 4.5 图生视频与首尾帧实测（@VxRender · 45s）](https://x.com/VxRender/status/2132575569489309966) |
| K45-387 | `excerpt` | `en` | 29s | 1:1 | @HeyThani | [Kling 4.5 图生视频与首尾帧实测（@HeyThani · 29s）](https://x.com/HeyThani/status/2132506573205315975) |
| K45-389 | `excerpt` | `en` | 45s | 16:9 | @RyuPixelAi | [Kling 4.5 图生视频与首尾帧实测（@RyuPixelAi · 45s）](https://x.com/RyuPixelAi/status/2132581907149865363) |
| K45-390 | `excerpt` | `en` | 37s | 16:9 | @joshesye | [Kling 4.5 图生视频与首尾帧实测（@joshesye · 37s）](https://x.com/joshesye/status/2132513563063501110) |
| K45-391 | `excerpt` | `en` | 43s | 16:9 | @FutureVibesAi | [Kling 4.5 图生视频与首尾帧实测（@FutureVibesAi · 43s）](https://x.com/FutureVibesAi/status/2132576004099154332) |
| K45-393 | `excerpt` | `en` | 15s | 21:9 | @CHAO2U_AI | [Kling 4.5 图生视频与首尾帧实测（@CHAO2U_AI · 15s）](https://x.com/CHAO2U_AI/status/2132581047082909706) |
| K45-394 | `excerpt` | `ko` | 30s | 16:9 | @hmmmmmm1458 | [韩区创作者 @hmmmmmm1458：图生视频与首尾帧实测（30s）](https://x.com/hmmmmmm1458/status/2132552222168990097) |
| K45-396 | `excerpt` | `ja` | 126s | 16:9 | @Toshi_nyaruo_AI | [日区创作者 @Toshi_nyaruo_AI：图生视频与首尾帧实测（126s）](https://x.com/Toshi_nyaruo_AI/status/2132318240022176227) |
| K45-398 | `excerpt` | `ja` | 45s | 21:9 | @ai_Tyler_no_bu | [日区创作者 @ai_Tyler_no_bu：图生视频与首尾帧实测（45s）](https://x.com/ai_Tyler_no_bu/status/2132407008871805296) |
| K45-399 | `excerpt` | `en` | 45s | 16:9 | @Arvin010717 | [Kling 4.5 图生视频与首尾帧实测（@Arvin010717 · 45s）](https://x.com/Arvin010717/status/2132580662251339877) |
| K45-403 | `excerpt` | `ja` | 45s | 16:9 | @poruru_ai | [日区创作者 @poruru_ai：图生视频与首尾帧实测（45s）](https://x.com/poruru_ai/status/2132518498081657014) |
| K45-408 | `excerpt` | `ja` | 45s | 16:9 | @KEETY2591756 | [日区创作者 @KEETY2591756：图生视频与首尾帧实测（45s）](https://x.com/KEETY2591756/status/2132500884760486032) |
| K45-409 | `excerpt` | `ja` | 30s | 1:1 | @szounft | [日区创作者 @szounft：图生视频与首尾帧实测（30s）](https://x.com/szounft/status/2132502591322116155) |
| K45-410 | `excerpt` | `ja` | 45s | 9:16 | @HanaPetalAI | [日区创作者 @HanaPetalAI：图生视频与首尾帧实测（45s）](https://x.com/HanaPetalAI/status/2132120676282904821) |
| K45-413 | `excerpt` | `en` | 45s | 16:9 | @whorange__ | [Kling 4.5 图生视频与首尾帧实测（@whorange__ · 45s）](https://x.com/whorange__/status/2132574598453473297) |
| K45-415 | `excerpt` | `en` | 42s | 1:1 | @carlaarodrigzz | [Kling 4.5 图生视频与首尾帧实测（@carlaarodrigzz · 42s）](https://x.com/carlaarodrigzz/status/2132581020105142626) |
| K45-420 | `excerpt` | `zh` | 45s | 16:9 | @joshesye | [Kling 4.5 图生视频与首尾帧实测实测（45s）](https://x.com/joshesye/status/2132512062266134988) |
| K45-424 | `excerpt` | `en` | 45s | 1:1 | @cesargomz29 | [Kling 4.5 图生视频与首尾帧实测（@cesargomz29 · 45s）](https://x.com/cesargomz29/status/2132583453225095463) |
| K45-427 | `excerpt` | `ja` | 15s | 1:1 | @szounft | [日区创作者 @szounft：图生视频与首尾帧实测（15s）](https://x.com/szounft/status/2132537952354074705) |
| K45-428 | `excerpt` | `en` | 45s | 16:9 | @CurieuxExplorer | [Kling 4.5 图生视频与首尾帧实测（@CurieuxExplorer · 45s）](https://x.com/CurieuxExplorer/status/2132578193593037298) |
| K45-429 | `excerpt` | `en` | 45s | 16:9 | @VxRender | [Kling 4.5 图生视频与首尾帧实测（@VxRender · 45s）](https://x.com/VxRender/status/2132583319216722395) |
| K45-432 | `excerpt` | `zh` | 45s | 16:9 | @nanyuan0412 | [kling 4.5 v02（45s）](https://x.com/nanyuan0412/status/2132520492133122230) |
| K45-433 | `excerpt` | `zh` | 42s | 16:9 | @Juntaohello | [GPT6.3Astra（42s）](https://x.com/Juntaohello/status/2132510071439704259) |
| K45-440 | `excerpt` | `en` | 45s | 16:9 | @crea_dei | [Kling 4.5 图生视频与首尾帧实测（@crea_dei · 45s）](https://x.com/crea_dei/status/2132578941353484728) |
| K45-445 | `excerpt` | `en` | 32s | 1:1 | @annepando | [Kling 4.5 图生视频与首尾帧实测（@annepando · 32s）](https://x.com/annepando/status/2132573301583294480) |
| K45-446 | `excerpt` | `en` | 45s | 16:9 | @darkhourspd | [Kling 4.5 图生视频与首尾帧实测（@darkhourspd · 45s）](https://x.com/darkhourspd/status/2132577490388525458) |
| K45-453 | `excerpt` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [日区创作者 @CHIBIKURO_QnQ：图生视频与首尾帧实测（15s）](https://x.com/CHIBIKURO_QnQ/status/2132547587287003407) |
| K45-454 | `excerpt` | `ja` | 45s | 16:9 | @sac_smartai | [日区创作者 @sac_smartai：图生视频与首尾帧实测（45s）](https://x.com/sac_smartai/status/2132430409883693335) |
| K45-457 | `excerpt` | `ja` | 15s | 1:1 | @szounft | [日区创作者 @szounft：图生视频与首尾帧实测（15s）](https://x.com/szounft/status/2132550189273751669) |
| K45-459 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：图生视频与首尾帧实测（46s）](https://x.com/FalconG_J/status/2132229569784828127) |
| K45-460 | `excerpt` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [日区创作者 @CHIBIKURO_QnQ：图生视频与首尾帧实测（15s）](https://x.com/CHIBIKURO_QnQ/status/2132567382099214623) |
| K45-461 | `excerpt` | `ja` | 45s | 16:9 | @pawfect_ai | [日区创作者 @pawfect_ai：图生视频与首尾帧实测（45s）](https://x.com/pawfect_ai/status/2131430364203917676) |
| K45-464 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [日区创作者 @FalconG_J：图生视频与首尾帧实测（46s）](https://x.com/FalconG_J/status/2132417079806673086) |
| K45-465 | `excerpt` | `en` | 45s | 1:1 | @maxwell_lenoir | [Kling 4.5 图生视频与首尾帧实测（@maxwell_lenoir · 45s）](https://x.com/maxwell_lenoir/status/2132582134238085417) |
| K45-466 | `excerpt` | `en` | 15s | 16:9 | @Ava_Sterling_Ai | [Kling 4.5 图生视频与首尾帧实测（@Ava_Sterling_Ai · 15s）](https://x.com/Ava_Sterling_Ai/status/2132510652921168368) |
| K45-471 | `excerpt` | `ja` | 45s | 16:9 | @ryo05m | [日区创作者 @ryo05m：图生视频与首尾帧实测（45s）](https://x.com/ryo05m/status/2132506157604577626) |
| K45-474 | `excerpt` | `en` | 45s | 21:9 | @yourtarundabas | [Kling 4.5 图生视频与首尾帧实测（@yourtarundabas · 45s）](https://x.com/yourtarundabas/status/2132570275611128209) |
| K45-476 | `excerpt` | `en` | 45s | 16:9 | @Beau_0x | [Kling 4.5 图生视频与首尾帧实测（@Beau_0x · 45s）](https://x.com/Beau_0x/status/2132559896440643672) |
| K45-477 | `excerpt` | `en` | 45s | 16:9 | @Gwsubsa | [Kling 4.5 图生视频与首尾帧实测（@Gwsubsa · 45s）](https://x.com/Gwsubsa/status/2132575278736306551) |
| K45-479 | `excerpt` | `en` | 45s | 16:9 | @shirawiggles | [Kling 4.5 图生视频与首尾帧实测（@shirawiggles · 45s）](https://x.com/shirawiggles/status/2132573691817193668) |
| K45-480 | `excerpt` | `en` | 45s | 16:9 | @miakasaackerman | [Kling 4.5 图生视频与首尾帧实测（@miakasaackerman · 45s）](https://x.com/miakasaackerman/status/2132579370661462386) |
| K45-484 | `excerpt` | `en` | 22s | 4:3 | @shirawiggles | [Kling 4.5 图生视频与首尾帧实测（@shirawiggles · 22s）](https://x.com/shirawiggles/status/2132581787180130578) |
| K45-494 | `excerpt` | `en` | 7s | 3:4 | @zioshere | [Kling 4.5 图生视频与首尾帧实测（@zioshere · 7s）](https://x.com/zioshere/status/2132404805154783359) |
| K45-496 | `excerpt` | `zh` | 45s | 21:9 | @2cjxo | [Kling 4.5 3D（45s）](https://x.com/2cjxo/status/2132045362919838158) |
| K45-498 | `excerpt` | `en` | 15s | 16:9 | @Aira368 | [Kling 4.5 图生视频与首尾帧实测（@Aira368 · 15s）](https://x.com/Aira368/status/2132504525772673306) |
| K45-507 | `excerpt` | `zh` | 71s | 9:16 | @Liyuecuihbe | [1212AI（71s）](https://x.com/Liyuecuihbe/status/2131545575195881610) |
| K45-511 | `excerpt` | `en` | 45s | 1:1 | @artimindArt | [Kling 4.5 图生视频与首尾帧实测（@artimindArt · 45s）](https://x.com/artimindArt/status/2132574023288594602) |
| K45-513 | `excerpt` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [日区创作者 @CHIBIKURO_QnQ：图生视频与首尾帧实测（15s）](https://x.com/CHIBIKURO_QnQ/status/2132584550182408583) |
| K45-518 | `excerpt` | `en` | 40s | 1:1 | @larwick | [Kling 4.5 图生视频与首尾帧实测（@larwick · 40s）](https://x.com/larwick/status/2132511948960862465) |
| K45-521 | `excerpt` | `en` | 29s | 1:1 | @varnakis | [Kling 4.5 图生视频与首尾帧实测（@varnakis · 29s）](https://x.com/varnakis/status/2132511931332501889) |
| K45-530 | `excerpt` | `en` | 45s | 16:9 | @Mingde_Yao | [Kling 4.5 图生视频与首尾帧实测（@Mingde_Yao · 45s）](https://x.com/Mingde_Yao/status/2132512049859264747) |
| K45-532 | `excerpt` | `ja` | 35s | 16:9 | @neko_shacho0808 | [日区创作者 @neko_shacho0808：图生视频与首尾帧实测（35s）](https://x.com/neko_shacho0808/status/2132555387480195127) |
| K45-536 | `excerpt` | `en` | 45s | 1:1 | @artimindArt | [Kling 4.5 图生视频与首尾帧实测（@artimindArt · 45s）](https://x.com/artimindArt/status/2132585324081500201) |
| K45-538 | `excerpt` | `en` | 45s | 1:1 | @artimindArt | [Kling 4.5 图生视频与首尾帧实测（@artimindArt · 45s）](https://x.com/artimindArt/status/2132584562333020367) |
| K45-539 | `excerpt` | `en` | 45s | 16:9 | @keneth_ai | [Kling 4.5 图生视频与首尾帧实测（@keneth_ai · 45s）](https://x.com/keneth_ai/status/2132583406454153616) |
| K45-540 | `excerpt` | `en` | 15s | 21:9 | @TernakAI1122 | [Kling 4.5 图生视频与首尾帧实测（@TernakAI1122 · 15s）](https://x.com/TernakAI1122/status/2132583839012905248) |
| K45-543 | `excerpt` | `en` | 45s | 16:9 | @TernakAI1122 | [Kling 4.5 图生视频与首尾帧实测（@TernakAI1122 · 45s）](https://x.com/TernakAI1122/status/2132582492368683257) |
| K45-544 | `excerpt` | `en` | 45s | 16:9 | @crea_dei | [Kling 4.5 图生视频与首尾帧实测（@crea_dei · 45s）](https://x.com/crea_dei/status/2132582608970338600) |

### 模型横评与实测对比（48 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-027 | `original` | `en` | 67s | 16:9 | @mxvdxn | [Kling 4.5 模型横评与社区对比（@mxvdxn · 67s）](https://x.com/mxvdxn/status/2131932051725275436) |
| K45-046 | `original` | `en` | 45s | 16:9 | @Mr_AI01 | [Kling 4.5 模型横评与社区对比（@Mr_AI01 · 45s）](https://x.com/Mr_AI01/status/2132496754608414953) |
| K45-053 | `original` | `en` | 45s | 16:9 | @AIBuzzNews | [Kling 4.5 模型横评与社区对比（@AIBuzzNews · 45s）](https://x.com/AIBuzzNews/status/2132492190572061176) |
| K45-065 | `original` | `en` | 45s | 16:9 | @plasm0 | [Kling 4.5 模型横评与社区对比（@plasm0 · 45s）](https://x.com/plasm0/status/2131894892901355572) |
| K45-068 | `original` | `en` | 45s | 21:9 | @siralexanderj | [Kling 4.5 模型横评与社区对比（@siralexanderj · 45s）](https://x.com/siralexanderj/status/2132436855740317707) |
| K45-077 | `original` | `en` | 38s | 9:16 | @Jenny_MommaLion | [Kling 4.5 模型横评与社区对比（@Jenny_MommaLion · 38s）](https://x.com/Jenny_MommaLion/status/2132570422097125596) |
| K45-078 | `original` | `en` | 45s | 9:16 | @Dheepanratnam | [Kling 4.5 模型横评与社区对比（@Dheepanratnam · 45s）](https://x.com/Dheepanratnam/status/2132511148394045859) |
| K45-101 | `original` | `ja` | 30s | 16:9 | @Shiro_Bako_ai | [日区创作者 @Shiro_Bako_ai：模型横评与社区对比（30s）](https://x.com/Shiro_Bako_ai/status/2131773451577004076) |
| K45-108 | `original` | `en` | 39s | 16:9 | @YaseenK7212 | [Kling 4.5 模型横评与社区对比（@YaseenK7212 · 39s）](https://x.com/YaseenK7212/status/2132511406566097323) |
| K45-122 | `method` | `en` | 30s | 1:1 | @bozurik | [Kling 4.5 模型横评与社区对比（@bozurik · 30s）](https://x.com/bozurik/status/2132545757114699901) |
| K45-131 | `method` | `en` | 30s | 9:16 | @imvn_noir | [Kling 4.5 模型横评与社区对比（@imvn_noir · 30s）](https://x.com/imvn_noir/status/2131962154530255295) |
| K45-133 | `method` | `en` | 45s | 1:1 | @maxxmalist | [Kling 4.5 模型横评与社区对比（@maxxmalist · 45s）](https://x.com/maxxmalist/status/2132527129053008337) |
| K45-134 | `method` | `ja` | 45s | 16:9 | @agi_aibusi | [日区创作者 @agi_aibusi：模型横评与社区对比（45s）](https://x.com/agi_aibusi/status/2131947265002770815) |
| K45-135 | `method` | `en` | 65s | 16:9 | @FotachuARGUY | [Kling 4.5 模型横评与社区对比（@FotachuARGUY · 65s）](https://x.com/FotachuARGUY/status/2132583111636537487) |
| K45-146 | `method` | `ja` | 43s | 16:9 | @akuai33 | [日区创作者 @akuai33：模型横评与社区对比（43s）](https://x.com/akuai33/status/2132503621220872685) |
| K45-149 | `method` | `en` | 45s | 4:3 | @Ryan_blake_ai | [Kling 4.5 模型横评与社区对比（@Ryan_blake_ai · 45s）](https://x.com/Ryan_blake_ai/status/2132507278687584681) |
| K45-153 | `method` | `ja` | 16s | 16:9 | @HanaPetalAI | [日区创作者 @HanaPetalAI：模型横评与社区对比（16s）](https://x.com/HanaPetalAI/status/2131731123625685074) |
| K45-157 | `method` | `ja` | 15s | 16:9 | @tanabe_fragm | [日区创作者 @tanabe_fragm：模型横评与社区对比（15s）](https://x.com/tanabe_fragm/status/2131703754953297998) |
| K45-163 | `method` | `ja` | 15s | 16:9 | @tanabe_fragm | [日区创作者 @tanabe_fragm：模型横评与社区对比（15s）](https://x.com/tanabe_fragm/status/2131702819082141900) |
| K45-172 | `method` | `ja` | 30s | 9:16 | @Botan_cr | [日区创作者 @Botan_cr：模型横评与社区对比（30s）](https://x.com/Botan_cr/status/2132560947067932765) |
| K45-174 | `method` | `en` | 45s | 1:1 | @MaAyyoub | [Kling 4.5 模型横评与社区对比（@MaAyyoub · 45s）](https://x.com/MaAyyoub/status/2132583085380182416) |
| K45-183 | `method` | `ja` | 5s | 16:9 | @kanta13jp1 | [日区创作者 @kanta13jp1：模型横评与社区对比（5s）](https://x.com/kanta13jp1/status/2131808473461727635) |
| K45-192 | `method` | `zh` | 45s | 16:9 | @atorias_5Y_ai | [Kling 4.5 模型横评与社区对比实测（45s）](https://x.com/atorias_5Y_ai/status/2132490157005934823) |
| K45-194 | `method` | `ja` | 44s | 16:9 | @atorias_5Y_ai | [日区创作者 @atorias_5Y_ai：模型横评与社区对比（44s）](https://x.com/atorias_5Y_ai/status/2132516978716037479) |
| K45-197 | `method` | `ja` | 14s | 4:3 | @HiromasaRanku | [日区创作者 @HiromasaRanku：模型横评与社区对比（14s）](https://x.com/HiromasaRanku/status/2132521987788677150) |
| K45-198 | `method` | `en` | 45s | 16:9 | @kaoframes | [Kling 4.5 模型横评与社区对比（@kaoframes · 45s）](https://x.com/kaoframes/status/2132522289732436403) |
| K45-202 | `excerpt` | `ja` | 45s | 16:9 | @28inkya | [日区创作者 @28inkya：模型横评与社区对比（45s）](https://x.com/28inkya/status/2131989481951756729) |
| K45-220 | `excerpt` | `en` | 30s | 1:1 | @thewahkeen | [Kling 4.5 模型横评与社区对比（@thewahkeen · 30s）](https://x.com/thewahkeen/status/2132502253424554180) |
| K45-223 | `excerpt` | `en` | 45s | 16:9 | @lexx_aura | [Kling 4.5 模型横评与社区对比（@lexx_aura · 45s）](https://x.com/lexx_aura/status/2131800277359489059) |
| K45-230 | `excerpt` | `en` | 15s | 1:1 | @aytyen | [Kling 4.5 模型横评与社区对比（@aytyen · 15s）](https://x.com/aytyen/status/2132543836908130619) |
| K45-252 | `excerpt` | `ja` | 22s | 16:9 | @sarasara_aiart | [日区创作者 @sarasara_aiart：模型横评与社区对比（22s）](https://x.com/sarasara_aiart/status/2132464785522659758) |
| K45-284 | `excerpt` | `en` | 25s | 1:1 | @aytyen | [Kling 4.5 模型横评与社区对比（@aytyen · 25s）](https://x.com/aytyen/status/2132507886777676095) |
| K45-299 | `excerpt` | `en` | 45s | 16:9 | @mxvdxn | [Kling 4.5 模型横评与社区对比（@mxvdxn · 45s）](https://x.com/mxvdxn/status/2131320303821140261) |
| K45-303 | `excerpt` | `en` | 12s | 9:16 | @patrickassale | [Kling 4.5 模型横评与社区对比（@patrickassale · 12s）](https://x.com/patrickassale/status/2131362529427247149) |
| K45-307 | `excerpt` | `en` | 30s | 16:9 | @lansenai | [Kling 4.5 模型横评与社区对比（@lansenai · 30s）](https://x.com/lansenai/status/2132512155547361711) |
| K45-354 | `excerpt` | `ja` | 12s | 9:16 | @tanabe_fragm | [日区创作者 @tanabe_fragm：模型横评与社区对比（12s）](https://x.com/tanabe_fragm/status/2131704354558341344) |
| K45-361 | `excerpt` | `zh` | 33s | 16:9 | @ohmyjosh_ai | [GPT-6.3 Kling 4.5seedance2.5（33s）](https://x.com/ohmyjosh_ai/status/2132017001287843893) |
| K45-378 | `excerpt` | `en` | 15s | 16:9 | @Mayz1169 | [Kling 4.5 模型横评与社区对比（@Mayz1169 · 15s）](https://x.com/Mayz1169/status/2132514302888407142) |
| K45-397 | `excerpt` | `en` | 30s | 16:9 | @NigelWatsonTFTC | [Kling 4.5 模型横评与社区对比（@NigelWatsonTFTC · 30s）](https://x.com/NigelWatsonTFTC/status/2131356321056178414) |
| K45-441 | `excerpt` | `en` | 93s | 16:9 | @aiuaiu921910 | [Kling 4.5 模型横评与社区对比（@aiuaiu921910 · 93s）](https://x.com/aiuaiu921910/status/2132575461108863116) |
| K45-442 | `excerpt` | `en` | 27s | 16:9 | @GMKriStar | [Kling 4.5 模型横评与社区对比（@GMKriStar · 27s）](https://x.com/GMKriStar/status/2132519968772116952) |
| K45-451 | `excerpt` | `en` | 42s | 16:9 | @DataChaz | [Kling 4.5 模型横评与社区对比（@DataChaz · 42s）](https://x.com/DataChaz/status/2132573693230612954) |
| K45-470 | `excerpt` | `en` | 45s | 16:9 | @carolletta | [Kling 4.5 模型横评与社区对比（@carolletta · 45s）](https://x.com/carolletta/status/2132585708279742800) |
| K45-483 | `excerpt` | `en` | 12s | 3:4 | @DJmarbo | [Kling 4.5 模型横评与社区对比（@DJmarbo · 12s）](https://x.com/DJmarbo/status/2131693490098897300) |
| K45-509 | `excerpt` | `zh` | 19s | 16:9 | @JiangLiuer222 | [Kling 4.5（19s）](https://x.com/JiangLiuer222/status/2132106162430419329) |
| K45-510 | `excerpt` | `zh` | 45s | 16:9 | @Jiro_Dev | [Kling 4.5（45s）](https://x.com/Jiro_Dev/status/2131396632856101076) |
| K45-516 | `excerpt` | `zh` | 45s | 16:9 | @esrhengwu | [Kling4.5 2（45s）](https://x.com/esrhengwu/status/2132516595692167409) |
| K45-524 | `excerpt` | `en` | 45s | 16:9 | @kate_osita_ | [Kling 4.5 模型横评与社区对比（@kate_osita_ · 45s）](https://x.com/kate_osita_/status/2132497107219366389) |
