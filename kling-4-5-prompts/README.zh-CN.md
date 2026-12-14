# Kling 4.5 Preview 开源提示词与 X 实测视频合集（227 个案例）

收录整理自 X（Twitter）英/日/中/韩创作者的 **227 个去重 Kling 4.5 Preview 真实视频案例**：含 **39 条作者公开原提示词**、**32 条工作流拆解**与 **156 条高赞实测成片**。

- **在线可搜索静态库（GitHub Pages）**：https://apimodels.github.io/kling-4-0-studio-benchmarks/kling-4-5-prompts/
- **APIMODELS 中文提示词库**：https://apimodels.app/zh/kling-4-5-prompts
- **完整 JSON 数据集（CC BY 4.0）**：[prompts.json](../docs/kling-4-5-prompts/prompts.json)
- **Python API 零依赖调用示例**：[run_kling45_prompt.py](./run_kling45_prompt.py)

## APIMODELS 统一 API 计费一览（`kling-4.5-preview`）

| 模式 | 分辨率 | 单价 | 5 秒 | 15 秒 | 45 秒 | 说明 |
| --- | --- | --- | --- | --- | --- | --- |
| 草稿试镜模式（480p Sample） | 480p（848x480） | `$0.065/秒` | `$0.325` | `$0.975` | `$2.925` | 快速验证分镜、口型与表演 |
| 1080p 成片 / 14 天原帧升清（`draft_task_id`） | 1080p（1888x1072） | `$0.25/秒` | `$1.25` | `$3.75` | `$11.25` | 14 天内传草稿 taskId 严格原帧升清 |
| 失败或被拒任务 | 任意 | `$0.00` | `$0.00` | `$0.00` | `$0.00` | 失败自动不扣费 |

## 七大分类索引

| 分类 | Slug | 案例数 | 站内直达 |
| --- | --- | --- | --- |
| 45 秒长镜头与多切分镜 | `45s-long-form` | 43 | https://apimodels.app/zh/kling-4-5-prompts/45s-long-form |
| 电影运镜与动作特效 | `cinema-action-vfx` | 40 | https://apimodels.app/zh/kling-4-5-prompts/cinema-action-vfx |
| 动漫、二维与风格化三维 | `anime-stylized` | 22 | https://apimodels.app/zh/kling-4-5-prompts/anime-stylized |
| 多语种对白与短剧表演 | `dialogue-audio-drama` | 29 | https://apimodels.app/zh/kling-4-5-prompts/dialogue-audio-drama |
| 商业广告与商品展示 | `commercial-product` | 24 | https://apimodels.app/zh/kling-4-5-prompts/commercial-product |
| 图生视频与首尾帧控制 | `i2v-first-last-frame` | 48 | https://apimodels.app/zh/kling-4-5-prompts/i2v-first-last-frame |
| 模型横评与实测对比 | `benchmarks-comparisons` | 21 | https://apimodels.app/zh/kling-4-5-prompts/benchmarks-comparisons |

## 全部 227 个案例分类明细

### 45 秒长镜头与多切分镜（43 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-025 | `original` | `en` | 45s | 16:9 | @Diplomeme | [Kling 4.5 45 秒长镜头与多切分镜（@Diplomeme · 45s）](https://x.com/Diplomeme/status/2132520055258902958) |
| K45-053 | `method` | `ja` | 45s | 16:9 | @333mic999 | [日区创作者 @333mic999：45 秒长镜头与多切分镜（45s）](https://x.com/333mic999/status/2132487048988901829) |
| K45-058 | `method` | `ko` | 53s | 16:9 | @newtake_korea | [韩区创作者 @newtake_korea：45 秒长镜头与多切分镜（53s）](https://x.com/newtake_korea/status/2132490805470531739) |
| K45-059 | `method` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：45 秒长镜头与多切分镜（45s）](https://x.com/Ryuki_Yano/status/2132470816394899773) |
| K45-062 | `method` | `en` | 45s | 16:9 | @AbemelechM | [Kling 4.5 45 秒长镜头与多切分镜（@AbemelechM · 45s）](https://x.com/AbemelechM/status/2132507985364623592) |
| K45-069 | `method` | `en` | 40s | 9:16 | @AI_Timemachine | [Kling 4.5 45 秒长镜头与多切分镜（@AI_Timemachine · 40s）](https://x.com/AI_Timemachine/status/2132520545304633850) |
| K45-072 | `excerpt` | `en` | 45s | 16:9 | @Artsvisiongb | [Kling 4.5 45 秒长镜头与多切分镜（@Artsvisiongb · 45s）](https://x.com/Artsvisiongb/status/2132185229800730888) |
| K45-079 | `excerpt` | `en` | 30s | 16:9 | @0xInk_ | [Kling 4.5 45 秒长镜头与多切分镜（@0xInk_ · 30s）](https://x.com/0xInk_/status/2132509583394656572) |
| K45-080 | `excerpt` | `ja` | 45s | 16:9 | @keshiAIart | [日区创作者 @keshiAIart：45 秒长镜头与多切分镜（45s）](https://x.com/keshiAIart/status/2132484829795271035) |
| K45-083 | `excerpt` | `ar` | 42s | 16:9 | @3zdfy | [Kling 4.5 45 秒长镜头与多切分镜（@3zdfy · 42s）](https://x.com/3zdfy/status/2132478010129342574) |
| K45-090 | `excerpt` | `tl` | 45s | 16:9 | @musisemot | [Kling 4.5 45 秒长镜头与多切分镜（@musisemot · 45s）](https://x.com/musisemot/status/2132504820057842157) |
| K45-096 | `excerpt` | `en` | 49s | 16:9 | @FotachuARGUY | [Kling 4.5 45 秒长镜头与多切分镜（@FotachuARGUY · 49s）](https://x.com/FotachuARGUY/status/2132500876560351567) |
| K45-098 | `excerpt` | `ja` | 29s | 9:16 | @aoki_tosh | [日区创作者 @aoki_tosh：45 秒长镜头与多切分镜（29s）](https://x.com/aoki_tosh/status/2132501702020595965) |
| K45-104 | `excerpt` | `ja` | 32s | 16:9 | @tebasaki3D | [日区创作者 @tebasaki3D：45 秒长镜头与多切分镜（32s）](https://x.com/tebasaki3D/status/2132459296697069778) |
| K45-108 | `excerpt` | `zh` | 45s | 3:4 | @sleepy0x13 | [Kling 4.5 3（45s）](https://x.com/sleepy0x13/status/2131589746812129759) |
| K45-109 | `excerpt` | `ja` | 44s | 16:9 | @wakawakkachan | [日区创作者 @wakawakkachan：45 秒长镜头与多切分镜（44s）](https://x.com/wakawakkachan/status/2132444075131609189) |
| K45-110 | `excerpt` | `en` | 45s | 16:9 | @Artedeingenio | [Kling 4.5 45 秒长镜头与多切分镜（@Artedeingenio · 45s）](https://x.com/Artedeingenio/status/2132504288853164543) |
| K45-111 | `excerpt` | `en` | 60s | 16:9 | @robiartec | [Kling 4.5 45 秒长镜头与多切分镜（@robiartec · 60s）](https://x.com/robiartec/status/2132506918249709929) |
| K45-123 | `excerpt` | `en` | 15s | 9:16 | @JamilAI55 | [Kling 4.5 45 秒长镜头与多切分镜（@JamilAI55 · 15s）](https://x.com/JamilAI55/status/2132507393070358616) |
| K45-125 | `excerpt` | `zh` | 42s | 16:9 | @ThanksuTrump | [Kling 4.5（42s）](https://x.com/ThanksuTrump/status/2132444439029379338) |
| K45-127 | `excerpt` | `en` | 45s | 16:9 | @Chengzilhy | [Kling 4.5 45 秒长镜头与多切分镜（@Chengzilhy · 45s）](https://x.com/Chengzilhy/status/2132516083601203637) |
| K45-129 | `excerpt` | `ja` | 45s | 9:16 | @alupbn121 | [日区创作者 @alupbn121：45 秒长镜头与多切分镜（45s）](https://x.com/alupbn121/status/2132462754133086621) |
| K45-130 | `excerpt` | `ja` | 30s | 16:9 | @_3912657840 | [日区创作者 @_3912657840：45 秒长镜头与多切分镜（30s）](https://x.com/_3912657840/status/2132494095604166842) |
| K45-131 | `excerpt` | `zh` | 42s | 16:9 | @jkjkjk3821889 | [kling 4.5（42s）](https://x.com/jkjkjk3821889/status/2132443981703446613) |
| K45-133 | `excerpt` | `en` | 30s | 9:16 | @DiabloNemesis | [Kling 4.5 45 秒长镜头与多切分镜（@DiabloNemesis · 30s）](https://x.com/DiabloNemesis/status/2132496189170016674) |
| K45-146 | `excerpt` | `ja` | 40s | 9:16 | @DiDiDi0045 | [日区创作者 @DiDiDi0045：45 秒长镜头与多切分镜（40s）](https://x.com/DiDiDi0045/status/2132465593857306701) |
| K45-157 | `excerpt` | `en` | 42s | 16:9 | @Tech_Apex0 | [Kling 4.5 45 秒长镜头与多切分镜（@Tech_Apex0 · 42s）](https://x.com/Tech_Apex0/status/2132512517578698772) |
| K45-159 | `excerpt` | `zh` | 45s | 16:9 | @kfthankyou | [Kling 4.5 45 秒长镜头与多切分镜实测（45s）](https://x.com/kfthankyou/status/2131941729842704442) |
| K45-166 | `excerpt` | `ko` | 45s | 1:1 | @mideum1004 | [韩区创作者 @mideum1004：45 秒长镜头与多切分镜（45s）](https://x.com/mideum1004/status/2132511753842110482) |
| K45-169 | `excerpt` | `ja` | 9s | 16:9 | @poruru_ai | [日区创作者 @poruru_ai：45 秒长镜头与多切分镜（9s）](https://x.com/poruru_ai/status/2132522547430424952) |
| K45-180 | `excerpt` | `zh` | 30s | 3:4 | @mmlong8 | [Kling 4.5 Preview（30s）](https://x.com/mmlong8/status/2132451551482720344) |
| K45-182 | `excerpt` | `en` | 185s | 16:9 | @LightmodeIsha | [Kling 4.5 45 秒长镜头与多切分镜（@LightmodeIsha · 185s）](https://x.com/LightmodeIsha/status/2132521276896170115) |
| K45-183 | `excerpt` | `ja` | 45s | 16:9 | @kinopioai_ai | [日区创作者 @kinopioai_ai：45 秒长镜头与多切分镜（45s）](https://x.com/kinopioai_ai/status/2132514905777725464) |
| K45-185 | `excerpt` | `zh` | 29s | 3:4 | @mmlong8 | [Kling 4.5 Preview（29s）](https://x.com/mmlong8/status/2131293205631246635) |
| K45-189 | `excerpt` | `en` | 25s | 16:9 | @HBCoop_ | [Kling 4.5 45 秒长镜头与多切分镜（@HBCoop_ · 25s）](https://x.com/HBCoop_/status/2132491898447392912) |
| K45-192 | `excerpt` | `ja` | 45s | 16:9 | @tetumemo | [日区创作者 @tetumemo：45 秒长镜头与多切分镜（45s）](https://x.com/tetumemo/status/2132426643704824178) |
| K45-193 | `excerpt` | `ja` | 41s | 16:9 | @bosusensei2 | [日区创作者 @bosusensei2：45 秒长镜头与多切分镜（41s）](https://x.com/bosusensei2/status/2132490947065946265) |
| K45-201 | `excerpt` | `zh` | 42s | 16:9 | @bbu66396115 | [Kling 4.5 Preview（42s）](https://x.com/bbu66396115/status/2132470001529737472) |
| K45-217 | `excerpt` | `tl` | 30s | 16:9 | @celsi_art | [Kling 4.5 45 秒长镜头与多切分镜（@celsi_art · 30s）](https://x.com/celsi_art/status/2132511867054809194) |
| K45-219 | `excerpt` | `ko` | 45s | 16:9 | @NiramanaAI | [韩区创作者 @NiramanaAI：45 秒长镜头与多切分镜（45s）](https://x.com/NiramanaAI/status/2131628012898746647) |
| K45-220 | `excerpt` | `en` | 45s | 16:9 | @AbemelechM | [Kling 4.5 45 秒长镜头与多切分镜（@AbemelechM · 45s）](https://x.com/AbemelechM/status/2132509385805205972) |
| K45-225 | `excerpt` | `fr` | 43s | 16:9 | @Millionla | [Kling 4.5 45 秒长镜头与多切分镜（@Millionla · 43s）](https://x.com/Millionla/status/2132522091576496367) |
| K45-226 | `excerpt` | `en` | 45s | 16:9 | @sehosohn | [Kling 4.5 45 秒长镜头与多切分镜（@sehosohn · 45s）](https://x.com/sehosohn/status/2132521686021108160) |

### 电影运镜与动作特效（40 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-012 | `original` | `ja` | 60s | 16:9 | @xc5_ | [日区创作者 @xc5_：电影运镜与动作特效（60s）](https://x.com/xc5_/status/2132512273164099735) |
| K45-015 | `original` | `en` | 18s | 16:9 | @renoiseai | [Kling 4.5 电影运镜与动作特效（@renoiseai · 18s）](https://x.com/renoiseai/status/2132498914167418984) |
| K45-029 | `original` | `zh` | 45s | 16:9 | @Minsi_AI | [Kling 4.5 电影运镜与动作特效实测（45s）](https://x.com/Minsi_AI/status/2131646691585777951) |
| K45-038 | `original` | `en` | 8s | 4:3 | @BeyondCtx | [Kling 4.5 电影运镜与动作特效（@BeyondCtx · 8s）](https://x.com/BeyondCtx/status/2132518513680212065) |
| K45-042 | `method` | `en` | 45s | 16:9 | @FellMentKE | [Kling 4.5 电影运镜与动作特效（@FellMentKE · 45s）](https://x.com/FellMentKE/status/2132497216862663077) |
| K45-044 | `method` | `en` | 15s | 16:9 | @AIwithkhan | [Kling 4.5 电影运镜与动作特效（@AIwithkhan · 15s）](https://x.com/AIwithkhan/status/2132506241352274275) |
| K45-047 | `method` | `zh` | 45s | 16:9 | @xiaohu | [Kling 4.5（45s）](https://x.com/xiaohu/status/2132494786926133459) |
| K45-048 | `method` | `en` | 15s | 16:9 | @iamrealsnow | [Kling 4.5 电影运镜与动作特效（@iamrealsnow · 15s）](https://x.com/iamrealsnow/status/2132510276453109916) |
| K45-063 | `method` | `ko` | 22s | 9:16 | @NiramanaAI | [韩区创作者 @NiramanaAI：电影运镜与动作特效（22s）](https://x.com/NiramanaAI/status/2131627881545822232) |
| K45-064 | `method` | `en` | 15s | 16:9 | @88C888 | [Kling 4.5 电影运镜与动作特效（@88C888 · 15s）](https://x.com/88C888/status/2132511262886289671) |
| K45-075 | `excerpt` | `zh` | 77s | 16:9 | @niulaibaola | [cg 4.5 Preview（77s）](https://x.com/niulaibaola/status/2132334738216296730) |
| K45-077 | `excerpt` | `en` | 180s | 16:9 | @Kling_ai | [Kling 4.5 电影运镜与动作特效（@Kling_ai · 180s）](https://x.com/Kling_ai/status/2132489260481613928) |
| K45-082 | `excerpt` | `zh` | 45s | 16:9 | @niulaibaola | [4.5,AI（45s）](https://x.com/niulaibaola/status/2132298635987808754) |
| K45-084 | `excerpt` | `en` | 45s | 16:9 | @dee_naliaks | [Kling 4.5 电影运镜与动作特效（@dee_naliaks · 45s）](https://x.com/dee_naliaks/status/2132498622650671365) |
| K45-089 | `excerpt` | `en` | 14s | 9:16 | @AIwithSynthia | [Kling 4.5 电影运镜与动作特效（@AIwithSynthia · 14s）](https://x.com/AIwithSynthia/status/2132512547358335419) |
| K45-091 | `excerpt` | `zh` | 45s | 21:9 | @xiaohu | [Kling 4.5 Preview（45s）](https://x.com/xiaohu/status/2131362694494388585) |
| K45-097 | `excerpt` | `en` | 15s | 16:9 | @SimplyAnnisa | [Kling 4.5 电影运镜与动作特效（@SimplyAnnisa · 15s）](https://x.com/SimplyAnnisa/status/2132505181917249790) |
| K45-114 | `excerpt` | `en` | 10s | 1:1 | @zodchiii | [Kling 4.5 电影运镜与动作特效（@zodchiii · 10s）](https://x.com/zodchiii/status/2132518452141416514) |
| K45-117 | `excerpt` | `en` | 20s | 21:9 | @os_orabi | [Kling 4.5 电影运镜与动作特效（@os_orabi · 20s）](https://x.com/os_orabi/status/2132513449150173410) |
| K45-122 | `excerpt` | `en` | 15s | 16:9 | @RizwanAly07 | [Kling 4.5 电影运镜与动作特效（@RizwanAly07 · 15s）](https://x.com/RizwanAly07/status/2132511464317747506) |
| K45-126 | `excerpt` | `zh` | 45s | 16:9 | @nanyuan0412 | [Kling 4.5 电影运镜与动作特效实测（45s）](https://x.com/nanyuan0412/status/2132500804649271638) |
| K45-147 | `excerpt` | `en` | 15s | 16:9 | @AlexM12jx | [Kling 4.5 电影运镜与动作特效（@AlexM12jx · 15s）](https://x.com/AlexM12jx/status/2132510121930740112) |
| K45-151 | `excerpt` | `en` | 15s | 16:9 | @mirali6is | [Kling 4.5 电影运镜与动作特效（@mirali6is · 15s）](https://x.com/mirali6is/status/2132515804881314234) |
| K45-155 | `excerpt` | `ja` | 40s | 16:9 | @lovart_jp | [日区创作者 @lovart_jp：电影运镜与动作特效（40s）](https://x.com/lovart_jp/status/2132492055792214416) |
| K45-158 | `excerpt` | `zh` | 30s | 16:9 | @lanshu | [Kling 4.5 Preview 45s（30s）](https://x.com/lanshu/status/2132255865206092234) |
| K45-165 | `excerpt` | `en` | 15s | 16:9 | @jji1jj | [Kling 4.5 电影运镜与动作特效（@jji1jj · 15s）](https://x.com/jji1jj/status/2132510392689869093) |
| K45-171 | `excerpt` | `zh` | 15s | 9:16 | @mmlong8 | [Kling 4.5 Preview（15s）](https://x.com/mmlong8/status/2131406760749785491) |
| K45-176 | `excerpt` | `en` | 44s | 16:9 | @ivnways | [Kling 4.5 电影运镜与动作特效（@ivnways · 44s）](https://x.com/ivnways/status/2132515172606460233) |
| K45-178 | `excerpt` | `ja` | 15s | 16:9 | @applete77191758 | [日区创作者 @applete77191758：电影运镜与动作特效（15s）](https://x.com/applete77191758/status/2132497402846400946) |
| K45-179 | `excerpt` | `ja` | 45s | 16:9 | @Mayone_Iz12 | [日区创作者 @Mayone_Iz12：电影运镜与动作特效（45s）](https://x.com/Mayone_Iz12/status/2132506373015691274) |
| K45-181 | `excerpt` | `en` | 15s | 16:9 | @girlxid | [Kling 4.5 电影运镜与动作特效（@girlxid · 15s）](https://x.com/girlxid/status/2132506463390035983) |
| K45-186 | `excerpt` | `zh` | 20s | 4:3 | @mmlong8 | [Kling 4.5 Preview（20s）](https://x.com/mmlong8/status/2131296798467879206) |
| K45-187 | `excerpt` | `ko` | 15s | 1:1 | @grrrr619 | [韩区创作者 @grrrr619：电影运镜与动作特效（15s）](https://x.com/grrrr619/status/2132330041929580633) |
| K45-195 | `excerpt` | `en` | 15s | 16:9 | @Bisma7465 | [Kling 4.5 电影运镜与动作特效（@Bisma7465 · 15s）](https://x.com/Bisma7465/status/2132513071583080892) |
| K45-205 | `excerpt` | `en` | 15s | 16:9 | @ai_anothony | [Kling 4.5 电影运镜与动作特效（@ai_anothony · 15s）](https://x.com/ai_anothony/status/2132512107057078553) |
| K45-208 | `excerpt` | `en` | 15s | 16:9 | @ryanCarerhq1 | [Kling 4.5 电影运镜与动作特效（@ryanCarerhq1 · 15s）](https://x.com/ryanCarerhq1/status/2132513417147580422) |
| K45-214 | `excerpt` | `en` | 18s | 16:9 | @Claireb_Ai | [Kling 4.5 电影运镜与动作特效（@Claireb_Ai · 18s）](https://x.com/Claireb_Ai/status/2132515316177731918) |
| K45-216 | `excerpt` | `en` | 3s | 16:9 | @NigelWatsonTFTC | [Kling 4.5 电影运镜与动作特效（@NigelWatsonTFTC · 3s）](https://x.com/NigelWatsonTFTC/status/2132511405748478240) |
| K45-221 | `excerpt` | `zh` | 45s | 16:9 | @jiajunfree | [4.5 Preview 45 #AI（45s）](https://x.com/jiajunfree/status/2132350277462470914) |
| K45-223 | `excerpt` | `en` | 15s | 16:9 | @Mr_Aiden_Ai | [Kling 4.5 电影运镜与动作特效（@Mr_Aiden_Ai · 15s）](https://x.com/Mr_Aiden_Ai/status/2132519804686966877) |

### 动漫、二维与风格化三维（22 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-019 | `original` | `ja` | 60s | 21:9 | @TapNow_JP | [日区创作者 @TapNow_JP：动漫与风格化动画（60s）](https://x.com/TapNow_JP/status/2132503294312419709) |
| K45-021 | `original` | `zh` | 30s | 16:9 | @Jackmudr | [Kling 4.5 动漫与风格化动画实测（30s）](https://x.com/Jackmudr/status/2132424610163327108) |
| K45-051 | `method` | `ja` | 52s | 16:9 | @NewtakeJP | [日区创作者 @NewtakeJP：动漫与风格化动画（52s）](https://x.com/NewtakeJP/status/2132493955493474608) |
| K45-057 | `method` | `ja` | 20s | 16:9 | @sankakuten91256 | [日区创作者 @sankakuten91256：动漫与风格化动画（20s）](https://x.com/sankakuten91256/status/2132472564828238243) |
| K45-073 | `excerpt` | `en` | 55s | 16:9 | @higgsfield | [Kling 4.5 动漫与风格化动画（@higgsfield · 55s）](https://x.com/higgsfield/status/2132490420454326661) |
| K45-074 | `excerpt` | `en` | 42s | 16:9 | @YaseenK7212 | [Kling 4.5 动漫与风格化动画（@YaseenK7212 · 42s）](https://x.com/YaseenK7212/status/2132440228300214604) |
| K45-081 | `excerpt` | `en` | 62s | 16:9 | @saizarkzs | [Kling 4.5 动漫与风格化动画（@saizarkzs · 62s）](https://x.com/saizarkzs/status/2132514488046018661) |
| K45-092 | `excerpt` | `zh` | 311s | 21:9 | @xiaohu | [Kling 4.5 动漫与风格化动画实测（311s）](https://x.com/xiaohu/status/2131410134723383471) |
| K45-105 | `excerpt` | `ja` | 32s | 16:9 | @renoiseaijp | [日区创作者 @renoiseaijp：动漫与风格化动画（32s）](https://x.com/renoiseaijp/status/2132485498509938795) |
| K45-124 | `excerpt` | `zh` | 32s | 16:9 | @happy20250912 | [45 ++Renoise Kling 4.5 Preview@renoiseai（32s）](https://x.com/happy20250912/status/2132487510727229754) |
| K45-128 | `excerpt` | `en` | 10s | 1:1 | @dyfwsammy | [Kling 4.5 动漫与风格化动画（@dyfwsammy · 10s）](https://x.com/dyfwsammy/status/2132520949283184941) |
| K45-143 | `excerpt` | `zh` | 45s | 1:1 | @derek_wall90176 | [4.5 Priview（45s）](https://x.com/derek_wall90176/status/2131312225348723151) |
| K45-148 | `excerpt` | `en` | 45s | 16:9 | @dinggenius2202 | [Kling 4.5 动漫与风格化动画（@dinggenius2202 · 45s）](https://x.com/dinggenius2202/status/2132512438847185272) |
| K45-149 | `excerpt` | `ja` | 50s | 16:9 | @TechTalkNAVI | [日区创作者 @TechTalkNAVI：动漫与风格化动画（50s）](https://x.com/TechTalkNAVI/status/2132508645753803132) |
| K45-168 | `excerpt` | `en` | 9s | 3:4 | @cyberbose_ai | [Kling 4.5 动漫与风格化动画（@cyberbose_ai · 9s）](https://x.com/cyberbose_ai/status/2132516332189196565) |
| K45-174 | `excerpt` | `en` | 32s | 16:9 | @kwirk_ai | [Kling 4.5 动漫与风格化动画（@kwirk_ai · 32s）](https://x.com/kwirk_ai/status/2132513363611836520) |
| K45-194 | `excerpt` | `zh` | 30s | 3:4 | @AyccAI | [Kling 4.5 Preview（30s）](https://x.com/AyccAI/status/2132296019044134937) |
| K45-198 | `excerpt` | `zh` | 15s | 16:9 | @0xCaib | [kling 4.5（15s）](https://x.com/0xCaib/status/2132521899423080537) |
| K45-202 | `excerpt` | `ja` | 30s | 4:3 | @nanohana_hanana | [日区创作者 @nanohana_hanana：动漫与风格化动画（30s）](https://x.com/nanohana_hanana/status/2132495435734646943) |
| K45-203 | `excerpt` | `zh` | 45s | 21:9 | @esrhengwu | [Kling 4.5 动漫与风格化动画实测（45s）](https://x.com/esrhengwu/status/2132518061173510460) |
| K45-211 | `excerpt` | `en` | 10s | 16:9 | @StableArtAI | [Kling 4.5 动漫与风格化动画（@StableArtAI · 10s）](https://x.com/StableArtAI/status/2132500795106922844) |
| K45-213 | `excerpt` | `zh` | 45s | 16:9 | @0x5668 | [Kling 4.5 动漫与风格化动画实测（45s）](https://x.com/0x5668/status/2132459550012063998) |

### 多语种对白与短剧表演（29 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-006 | `original` | `en` | 45s | 16:9 | @AngryTomtweets | [Kling 4.5 多语种对白与短剧（@AngryTomtweets · 45s）](https://x.com/AngryTomtweets/status/2132495663686623509) |
| K45-013 | `original` | `en` | 45s | 16:9 | @HowThingsWork_ | [Kling 4.5 多语种对白与短剧（@HowThingsWork_ · 45s）](https://x.com/HowThingsWork_/status/2132506248192893261) |
| K45-017 | `original` | `en` | 45s | 16:9 | @alfariz220 | [Kling 4.5 多语种对白与短剧（@alfariz220 · 45s）](https://x.com/alfariz220/status/2132516085077602610) |
| K45-020 | `original` | `en` | 45s | 16:9 | @HowThingsWork_ | [Kling 4.5 多语种对白与短剧（@HowThingsWork_ · 45s）](https://x.com/HowThingsWork_/status/2132506250495627400) |
| K45-026 | `original` | `en` | 60s | 16:9 | @BatsouElef | [Kling 4.5 多语种对白与短剧（@BatsouElef · 60s）](https://x.com/BatsouElef/status/2132506878387044794) |
| K45-027 | `original` | `en` | 40s | 16:9 | @OpenDesignHQ | [Kling 4.5 多语种对白与短剧（@OpenDesignHQ · 40s）](https://x.com/OpenDesignHQ/status/2132521796171911288) |
| K45-045 | `method` | `en` | 14s | 9:16 | @meng_dagg695 | [Kling 4.5 多语种对白与短剧（@meng_dagg695 · 14s）](https://x.com/meng_dagg695/status/2132509822230863892) |
| K45-054 | `method` | `en` | 12s | 16:9 | @drzubi01 | [Kling 4.5 多语种对白与短剧（@drzubi01 · 12s）](https://x.com/drzubi01/status/2132519123800432904) |
| K45-056 | `method` | `en` | 45s | 16:9 | @blackfalconsw | [Kling 4.5 多语种对白与短剧（@blackfalconsw · 45s）](https://x.com/blackfalconsw/status/2132513479961772082) |
| K45-065 | `method` | `en` | 39s | 16:9 | @victorpfreitas | [Kling 4.5 多语种对白与短剧（@victorpfreitas · 39s）](https://x.com/victorpfreitas/status/2132510052766699946) |
| K45-066 | `method` | `en` | 20s | 16:9 | @LiamEtherson | [Kling 4.5 多语种对白与短剧（@LiamEtherson · 20s）](https://x.com/LiamEtherson/status/2132515310280257547) |
| K45-094 | `excerpt` | `en` | 15s | 16:9 | @AIwithWania | [Kling 4.5 多语种对白与短剧（@AIwithWania · 15s）](https://x.com/AIwithWania/status/2132506297849307406) |
| K45-100 | `excerpt` | `zh` | 310s | 21:9 | @xiaohu | [Kling 4.5 Preview（310s）](https://x.com/xiaohu/status/2131625593888452885) |
| K45-102 | `excerpt` | `en` | 12s | 16:9 | @john_my07 | [Kling 4.5 多语种对白与短剧（@john_my07 · 12s）](https://x.com/john_my07/status/2132507575845597536) |
| K45-112 | `excerpt` | `en` | 15s | 16:9 | @Strength04_X | [Kling 4.5 多语种对白与短剧（@Strength04_X · 15s）](https://x.com/Strength04_X/status/2132511875715997741) |
| K45-116 | `excerpt` | `en` | 15s | 16:9 | @TaliaAariz | [Kling 4.5 多语种对白与短剧（@TaliaAariz · 15s）](https://x.com/TaliaAariz/status/2132509326648410191) |
| K45-119 | `excerpt` | `en` | 15s | 9:16 | @imMivra | [Kling 4.5 多语种对白与短剧（@imMivra · 15s）](https://x.com/imMivra/status/2132513309849247958) |
| K45-121 | `excerpt` | `en` | 63s | 16:9 | @Kling_ai | [Kling 4.5 多语种对白与短剧（@Kling_ai · 63s）](https://x.com/Kling_ai/status/2132520998549307525) |
| K45-141 | `excerpt` | `en` | 45s | 21:9 | @ivnways | [Kling 4.5 多语种对白与短剧（@ivnways · 45s）](https://x.com/ivnways/status/2132502651413938526) |
| K45-152 | `excerpt` | `zh` | 45s | 3:4 | @mmlong8 | [Kling 4.5 Preview @kling_ai（45s）](https://x.com/mmlong8/status/2131291660206432408) |
| K45-162 | `excerpt` | `en` | 20s | 16:9 | @Vivienn1145 | [Kling 4.5 多语种对白与短剧（@Vivienn1145 · 20s）](https://x.com/Vivienn1145/status/2132509867353182382) |
| K45-170 | `excerpt` | `en` | 45s | 16:9 | @opener_ai | [Kling 4.5 多语种对白与短剧（@opener_ai · 45s）](https://x.com/opener_ai/status/2132500518140535006) |
| K45-172 | `excerpt` | `en` | 20s | 16:9 | @VictoriaBlddd | [Kling 4.5 多语种对白与短剧（@VictoriaBlddd · 20s）](https://x.com/VictoriaBlddd/status/2132511318888657338) |
| K45-196 | `excerpt` | `en` | 15s | 16:9 | @munzxsdv | [Kling 4.5 多语种对白与短剧（@munzxsdv · 15s）](https://x.com/munzxsdv/status/2132512313974677567) |
| K45-207 | `excerpt` | `en` | 15s | 16:9 | @MrsOliviA__ | [Kling 4.5 多语种对白与短剧（@MrsOliviA__ · 15s）](https://x.com/MrsOliviA__/status/2132514089964626021) |
| K45-210 | `excerpt` | `en` | 15s | 16:9 | @Aryankhan12_ | [Kling 4.5 多语种对白与短剧（@Aryankhan12_ · 15s）](https://x.com/Aryankhan12_/status/2132512416739086712) |
| K45-222 | `excerpt` | `en` | 18s | 16:9 | @Hwypanda | [Kling 4.5 多语种对白与短剧（@Hwypanda · 18s）](https://x.com/Hwypanda/status/2132516794737057841) |
| K45-224 | `excerpt` | `ja` | 26s | 16:9 | @aokidavid149029 | [日区创作者 @aokidavid149029：多语种对白与短剧（26s）](https://x.com/aokidavid149029/status/2132517309998915640) |
| K45-227 | `excerpt` | `en` | 45s | 16:9 | @lscape_ai | [Kling 4.5 多语种对白与短剧（@lscape_ai · 45s）](https://x.com/lscape_ai/status/2132521316045689142) |

### 商业广告与商品展示（24 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-001 | `original` | `en` | 45s | 16:9 | @YaseenK7212 | [Kling 4.5 商业广告与商品展示（@YaseenK7212 · 45s）](https://x.com/YaseenK7212/status/2132511396319404219) |
| K45-002 | `original` | `en` | 44s | 16:9 | @n__deborah | [Kling 4.5 商业广告与商品展示（@n__deborah · 44s）](https://x.com/n__deborah/status/2132499637143732538) |
| K45-003 | `original` | `en` | 45s | 16:9 | @VermaAakash3 | [Kling 4.5 商业广告与商品展示（@VermaAakash3 · 45s）](https://x.com/VermaAakash3/status/2132439002951426152) |
| K45-004 | `original` | `en` | 45s | 16:9 | @GlitterPixely | [Kling 4.5 商业广告与商品展示（@GlitterPixely · 45s）](https://x.com/GlitterPixely/status/2132486054884122638) |
| K45-008 | `original` | `en` | 45s | 16:9 | @minchoi | [Kling 4.5 商业广告与商品展示（@minchoi · 45s）](https://x.com/minchoi/status/2132517559983276157) |
| K45-010 | `original` | `en` | 45s | 21:9 | @Aura_lixx | [Kling 4.5 商业广告与商品展示（@Aura_lixx · 45s）](https://x.com/Aura_lixx/status/2132514310907977910) |
| K45-022 | `original` | `zh` | 45s | 3:4 | @OLDPANN | [Kling 4.5 Preview（45s）](https://x.com/OLDPANN/status/2131320189375627514) |
| K45-024 | `original` | `en` | 45s | 1:1 | @growthjmz | [Kling 4.5 商业广告与商品展示（@growthjmz · 45s）](https://x.com/growthjmz/status/2132522411799036290) |
| K45-030 | `original` | `en` | 15s | 4:3 | @heyitskevinai | [Kling 4.5 商业广告与商品展示（@heyitskevinai · 15s）](https://x.com/heyitskevinai/status/2132504916359102539) |
| K45-031 | `original` | `en` | 45s | 16:9 | @Tec_Ethan | [Kling 4.5 商业广告与商品展示（@Tec_Ethan · 45s）](https://x.com/Tec_Ethan/status/2132517278357037104) |
| K45-032 | `original` | `zh` | 211s | 9:16 | @aigewu | [Kling 4.5 商业广告与商品展示实测（211s）](https://x.com/aigewu/status/2131543497035653360) |
| K45-036 | `original` | `en` | 45s | 16:9 | @Irvan_Br | [Kling 4.5 商业广告与商品展示（@Irvan_Br · 45s）](https://x.com/Irvan_Br/status/2132519797183373667) |
| K45-037 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [日区创作者 @not_fukuda：商业广告与商品展示（45s）](https://x.com/not_fukuda/status/2132518057340002592) |
| K45-052 | `method` | `en` | 45s | 16:9 | @eva_morgan_ai | [Kling 4.5 商业广告与商品展示（@eva_morgan_ai · 45s）](https://x.com/eva_morgan_ai/status/2132507222060229073) |
| K45-060 | `method` | `zh` | 45s | 16:9 | @derek_wall90176 | [4.5 Preview480P（45s）](https://x.com/derek_wall90176/status/2131429545807126750) |
| K45-061 | `method` | `en` | 45s | 16:9 | @maxjean__ | [Kling 4.5 商业广告与商品展示（@maxjean__ · 45s）](https://x.com/maxjean__/status/2132513363091476708) |
| K45-085 | `excerpt` | `en` | 45s | 16:9 | @AIwithkhan | [Kling 4.5 商业广告与商品展示（@AIwithkhan · 45s）](https://x.com/AIwithkhan/status/2132463366933209200) |
| K45-135 | `excerpt` | `en` | 30s | 1:1 | @gnzzalo_ | [Kling 4.5 商业广告与商品展示（@gnzzalo_ · 30s）](https://x.com/gnzzalo_/status/2132519728002240706) |
| K45-137 | `excerpt` | `en` | 30s | 1:1 | @robrtcode | [Kling 4.5 商业广告与商品展示（@robrtcode · 30s）](https://x.com/robrtcode/status/2132518418935132510) |
| K45-153 | `excerpt` | `en` | 30s | 1:1 | @nrqa__ | [Kling 4.5 商业广告与商品展示（@nrqa__ · 30s）](https://x.com/nrqa__/status/2132518032576758163) |
| K45-184 | `excerpt` | `en` | 45s | 16:9 | @BestAIGamesX | [Kling 4.5 商业广告与商品展示（@BestAIGamesX · 45s）](https://x.com/BestAIGamesX/status/2132509167420371439) |
| K45-191 | `excerpt` | `en` | 45s | 16:9 | @Lets_Jessi | [Kling 4.5 商业广告与商品展示（@Lets_Jessi · 45s）](https://x.com/Lets_Jessi/status/2132498185742594466) |
| K45-212 | `excerpt` | `en` | 12s | 1:1 | @clayul | [Kling 4.5 商业广告与商品展示（@clayul · 12s）](https://x.com/clayul/status/2132521233115672941) |
| K45-218 | `excerpt` | `en` | 12s | 1:1 | @Marko_Poly | [Kling 4.5 商业广告与商品展示（@Marko_Poly · 12s）](https://x.com/Marko_Poly/status/2132521213205377062) |

### 图生视频与首尾帧控制（48 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-005 | `original` | `ja` | 46s | 16:9 | @yuuuki_ai | [日区创作者 @yuuuki_ai：图生视频与首尾帧实测（46s）](https://x.com/yuuuki_ai/status/2132449544701186158) |
| K45-009 | `original` | `ja` | 45s | 16:9 | @ICO_AIvideo | [日区创作者 @ICO_AIvideo：图生视频与首尾帧实测（45s）](https://x.com/ICO_AIvideo/status/2132500078338416964) |
| K45-014 | `original` | `en` | 60s | 21:9 | @TapNow_AI | [Kling 4.5 图生视频与首尾帧实测（@TapNow_AI · 60s）](https://x.com/TapNow_AI/status/2132502138848780772) |
| K45-016 | `original` | `ja` | 45s | 16:9 | @nanat_anna | [日区创作者 @nanat_anna：图生视频与首尾帧实测（45s）](https://x.com/nanat_anna/status/2132428749169987803) |
| K45-028 | `original` | `en` | 20s | 1:1 | @itsPolloAI | [Kling 4.5 图生视频与首尾帧实测（@itsPolloAI · 20s）](https://x.com/itsPolloAI/status/2132521004106699163) |
| K45-033 | `original` | `en` | 45s | 16:9 | @MartinSzerment | [Kling 4.5 图生视频与首尾帧实测（@MartinSzerment · 45s）](https://x.com/MartinSzerment/status/2132490122708787336) |
| K45-035 | `original` | `zh` | 45s | 16:9 | @hbzanclub | [Kling 4.5 Preview early access（45s）](https://x.com/hbzanclub/status/2132370000564584808) |
| K45-039 | `original` | `en` | 25s | 16:9 | @ForAllaNov | [Kling 4.5 图生视频与首尾帧实测（@ForAllaNov · 25s）](https://x.com/ForAllaNov/status/2132488530177986695) |
| K45-040 | `method` | `ja` | 45s | 16:9 | @akuai33 | [日区创作者 @akuai33：图生视频与首尾帧实测（45s）](https://x.com/akuai33/status/2132032184437637246) |
| K45-041 | `method` | `en` | 37s | 1:1 | @D_studioproject | [Kling 4.5 图生视频与首尾帧实测（@D_studioproject · 37s）](https://x.com/D_studioproject/status/2132509219450765490) |
| K45-043 | `method` | `ja` | 45s | 16:9 | @Ryuki_Yano | [日区创作者 @Ryuki_Yano：图生视频与首尾帧实测（45s）](https://x.com/Ryuki_Yano/status/2132435655686869422) |
| K45-046 | `method` | `ja` | 50s | 16:9 | @boke_ai | [日区创作者 @boke_ai：图生视频与首尾帧实测（50s）](https://x.com/boke_ai/status/2132447785152917518) |
| K45-055 | `method` | `zh` | 45s | 1:1 | @derek_wall90176 | [4.5 preview 45480P“”（45s）](https://x.com/derek_wall90176/status/2131259526561325362) |
| K45-076 | `excerpt` | `en` | 25s | 1:1 | @madmadhere | [Kling 4.5 图生视频与首尾帧实测（@madmadhere · 25s）](https://x.com/madmadhere/status/2132493513162182793) |
| K45-086 | `excerpt` | `en` | 20s | 1:1 | @0xRhinoX | [Kling 4.5 图生视频与首尾帧实测（@0xRhinoX · 20s）](https://x.com/0xRhinoX/status/2132511152617775115) |
| K45-088 | `excerpt` | `en` | 20s | 1:1 | @0xOrionVega | [Kling 4.5 图生视频与首尾帧实测（@0xOrionVega · 20s）](https://x.com/0xOrionVega/status/2132512990993797475) |
| K45-093 | `excerpt` | `zh` | 45s | 16:9 | @anglina0514 | [Kling 4.5 图生视频与首尾帧实测实测（45s）](https://x.com/anglina0514/status/2132398739734356076) |
| K45-095 | `excerpt` | `ja` | 57s | 3:4 | @seiiiiiiiiiiru | [日区创作者 @seiiiiiiiiiiru：图生视频与首尾帧实测（57s）](https://x.com/seiiiiiiiiiiru/status/2132492359388811564) |
| K45-101 | `excerpt` | `ja` | 30s | 16:9 | @hiromi_sound | [日区创作者 @hiromi_sound：图生视频与首尾帧实测（30s）](https://x.com/hiromi_sound/status/2132474192562094302) |
| K45-103 | `excerpt` | `en` | 45s | 1:1 | @charlenehtz | [Kling 4.5 图生视频与首尾帧实测（@charlenehtz · 45s）](https://x.com/charlenehtz/status/2132513931407065197) |
| K45-106 | `excerpt` | `ja` | 45s | 16:9 | @hiromi_sound | [日区创作者 @hiromi_sound：图生视频与首尾帧实测（45s）](https://x.com/hiromi_sound/status/2132445080174907503) |
| K45-113 | `excerpt` | `en` | 30s | 1:1 | @naldzyul | [Kling 4.5 图生视频与首尾帧实测（@naldzyul · 30s）](https://x.com/naldzyul/status/2132517041269875128) |
| K45-115 | `excerpt` | `ja` | 45s | 16:9 | @IntLab0000 | [日区创作者 @IntLab0000：图生视频与首尾帧实测（45s）](https://x.com/IntLab0000/status/2132512632410431659) |
| K45-118 | `excerpt` | `en` | 33s | 1:1 | @leilamakes | [Kling 4.5 图生视频与首尾帧实测（@leilamakes · 33s）](https://x.com/leilamakes/status/2132521910009237640) |
| K45-120 | `excerpt` | `en` | 30s | 1:1 | @deanwperkins | [Kling 4.5 图生视频与首尾帧实测（@deanwperkins · 30s）](https://x.com/deanwperkins/status/2132519964590678322) |
| K45-132 | `excerpt` | `ja` | 45s | 16:9 | @DiDiDi0045 | [日区创作者 @DiDiDi0045：图生视频与首尾帧实测（45s）](https://x.com/DiDiDi0045/status/2132428111757402141) |
| K45-136 | `excerpt` | `ja` | 35s | 1:1 | @sarasara_aiart | [日区创作者 @sarasara_aiart：图生视频与首尾帧实测（35s）](https://x.com/sarasara_aiart/status/2132520069792186865) |
| K45-138 | `excerpt` | `zh` | 37s | 16:9 | @joshesye | [Kling 4.5 图生视频与首尾帧实测实测（37s）](https://x.com/joshesye/status/2132514495331520601) |
| K45-140 | `excerpt` | `en` | 45s | 1:1 | @arceyul | [Kling 4.5 图生视频与首尾帧实测（@arceyul · 45s）](https://x.com/arceyul/status/2132513905247244480) |
| K45-142 | `excerpt` | `zh` | 29s | 1:1 | @laizhi2001 | [Kling 4.5 图生视频与首尾帧实测实测（29s）](https://x.com/laizhi2001/status/2132498545714532482) |
| K45-144 | `excerpt` | `en` | 29s | 1:1 | @HeyThani | [Kling 4.5 图生视频与首尾帧实测（@HeyThani · 29s）](https://x.com/HeyThani/status/2132506573205315975) |
| K45-145 | `excerpt` | `en` | 37s | 16:9 | @joshesye | [Kling 4.5 图生视频与首尾帧实测（@joshesye · 37s）](https://x.com/joshesye/status/2132513563063501110) |
| K45-150 | `excerpt` | `ja` | 45s | 16:9 | @poruru_ai | [日区创作者 @poruru_ai：图生视频与首尾帧实测（45s）](https://x.com/poruru_ai/status/2132518498081657014) |
| K45-154 | `excerpt` | `ja` | 45s | 16:9 | @KEETY2591756 | [日区创作者 @KEETY2591756：图生视频与首尾帧实测（45s）](https://x.com/KEETY2591756/status/2132500884760486032) |
| K45-156 | `excerpt` | `ja` | 30s | 1:1 | @szounft | [日区创作者 @szounft：图生视频与首尾帧实测（30s）](https://x.com/szounft/status/2132502591322116155) |
| K45-160 | `excerpt` | `zh` | 45s | 16:9 | @joshesye | [Kling 4.5 图生视频与首尾帧实测实测（45s）](https://x.com/joshesye/status/2132512062266134988) |
| K45-161 | `excerpt` | `en` | 15s | 1:1 | @polloai_creator | [Kling 4.5 图生视频与首尾帧实测（@polloai_creator · 15s）](https://x.com/polloai_creator/status/2132505644091445627) |
| K45-163 | `excerpt` | `zh` | 45s | 16:9 | @nanyuan0412 | [kling 4.5 preview v02（45s）](https://x.com/nanyuan0412/status/2132520492133122230) |
| K45-164 | `excerpt` | `zh` | 42s | 16:9 | @Juntaohello | [GPT6.3Astra（42s）](https://x.com/Juntaohello/status/2132510071439704259) |
| K45-173 | `excerpt` | `ja` | 45s | 16:9 | @sac_smartai | [日区创作者 @sac_smartai：图生视频与首尾帧实测（45s）](https://x.com/sac_smartai/status/2132430409883693335) |
| K45-175 | `excerpt` | `en` | 15s | 16:9 | @Ava_Sterling_Ai | [Kling 4.5 图生视频与首尾帧实测（@Ava_Sterling_Ai · 15s）](https://x.com/Ava_Sterling_Ai/status/2132510652921168368) |
| K45-177 | `excerpt` | `ja` | 45s | 16:9 | @ryo05m | [日区创作者 @ryo05m：图生视频与首尾帧实测（45s）](https://x.com/ryo05m/status/2132506157604577626) |
| K45-188 | `excerpt` | `zh` | 45s | 21:9 | @2cjxo | [Kling 4.5 preview 3D（45s）](https://x.com/2cjxo/status/2132045362919838158) |
| K45-190 | `excerpt` | `en` | 15s | 16:9 | @Aira368 | [Kling 4.5 图生视频与首尾帧实测（@Aira368 · 15s）](https://x.com/Aira368/status/2132504525772673306) |
| K45-197 | `excerpt` | `zh` | 71s | 9:16 | @Liyuecuihbe | [1212AI（71s）](https://x.com/Liyuecuihbe/status/2131545575195881610) |
| K45-206 | `excerpt` | `en` | 40s | 1:1 | @larwick | [Kling 4.5 图生视频与首尾帧实测（@larwick · 40s）](https://x.com/larwick/status/2132511948960862465) |
| K45-209 | `excerpt` | `en` | 29s | 1:1 | @varnakis | [Kling 4.5 图生视频与首尾帧实测（@varnakis · 29s）](https://x.com/varnakis/status/2132511931332501889) |
| K45-215 | `excerpt` | `en` | 45s | 16:9 | @Mingde_Yao | [Kling 4.5 图生视频与首尾帧实测（@Mingde_Yao · 45s）](https://x.com/Mingde_Yao/status/2132512049859264747) |

### 模型横评与实测对比（21 个）

| 编号 | 类型 | 语言 | 时长 | 画幅 | 作者 | 案例标题与原帖 |
| --- | --- | --- | --- | --- | --- | --- |
| K45-007 | `original` | `en` | 45s | 16:9 | @Mr_AI01 | [Kling 4.5 模型横评与社区对比（@Mr_AI01 · 45s）](https://x.com/Mr_AI01/status/2132496754608414953) |
| K45-011 | `original` | `en` | 45s | 16:9 | @AIBuzzNews | [Kling 4.5 模型横评与社区对比（@AIBuzzNews · 45s）](https://x.com/AIBuzzNews/status/2132492190572061176) |
| K45-018 | `original` | `en` | 45s | 21:9 | @siralexanderj | [Kling 4.5 模型横评与社区对比（@siralexanderj · 45s）](https://x.com/siralexanderj/status/2132436855740317707) |
| K45-023 | `original` | `en` | 45s | 9:16 | @Dheepanratnam | [Kling 4.5 模型横评与社区对比（@Dheepanratnam · 45s）](https://x.com/Dheepanratnam/status/2132511148394045859) |
| K45-034 | `original` | `en` | 39s | 16:9 | @YaseenK7212 | [Kling 4.5 模型横评与社区对比（@YaseenK7212 · 39s）](https://x.com/YaseenK7212/status/2132511406566097323) |
| K45-049 | `method` | `ja` | 43s | 16:9 | @akuai33 | [日区创作者 @akuai33：模型横评与社区对比（43s）](https://x.com/akuai33/status/2132503621220872685) |
| K45-050 | `method` | `en` | 45s | 4:3 | @Ryan_blake_ai | [Kling 4.5 模型横评与社区对比（@Ryan_blake_ai · 45s）](https://x.com/Ryan_blake_ai/status/2132507278687584681) |
| K45-067 | `method` | `zh` | 45s | 16:9 | @atorias_5Y_ai | [Kling 4.5 模型横评与社区对比实测（45s）](https://x.com/atorias_5Y_ai/status/2132490157005934823) |
| K45-068 | `method` | `ja` | 44s | 16:9 | @atorias_5Y_ai | [日区创作者 @atorias_5Y_ai：模型横评与社区对比（44s）](https://x.com/atorias_5Y_ai/status/2132516978716037479) |
| K45-070 | `method` | `ja` | 14s | 4:3 | @HiromasaRanku | [日区创作者 @HiromasaRanku：模型横评与社区对比（14s）](https://x.com/HiromasaRanku/status/2132521987788677150) |
| K45-071 | `method` | `en` | 45s | 16:9 | @kaoframes | [Kling 4.5 模型横评与社区对比（@kaoframes · 45s）](https://x.com/kaoframes/status/2132522289732436403) |
| K45-078 | `excerpt` | `en` | 30s | 1:1 | @thewahkeen | [Kling 4.5 模型横评与社区对比（@thewahkeen · 30s）](https://x.com/thewahkeen/status/2132502253424554180) |
| K45-087 | `excerpt` | `ja` | 22s | 16:9 | @sarasara_aiart | [日区创作者 @sarasara_aiart：模型横评与社区对比（22s）](https://x.com/sarasara_aiart/status/2132464785522659758) |
| K45-099 | `excerpt` | `en` | 25s | 1:1 | @aytyen | [Kling 4.5 模型横评与社区对比（@aytyen · 25s）](https://x.com/aytyen/status/2132507886777676095) |
| K45-107 | `excerpt` | `en` | 30s | 16:9 | @lansenai | [Kling 4.5 模型横评与社区对比（@lansenai · 30s）](https://x.com/lansenai/status/2132512155547361711) |
| K45-134 | `excerpt` | `zh` | 33s | 16:9 | @ohmyjosh_ai | [GPT-6.3 Kling 4.5seedance2.5（33s）](https://x.com/ohmyjosh_ai/status/2132017001287843893) |
| K45-139 | `excerpt` | `en` | 15s | 16:9 | @Mayz1169 | [Kling 4.5 模型横评与社区对比（@Mayz1169 · 15s）](https://x.com/Mayz1169/status/2132514302888407142) |
| K45-167 | `excerpt` | `en` | 27s | 16:9 | @GMKriStar | [Kling 4.5 模型横评与社区对比（@GMKriStar · 27s）](https://x.com/GMKriStar/status/2132519968772116952) |
| K45-199 | `excerpt` | `zh` | 19s | 16:9 | @JiangLiuer222 | [Kling 4.5（19s）](https://x.com/JiangLiuer222/status/2132106162430419329) |
| K45-200 | `excerpt` | `zh` | 45s | 16:9 | @Jiro_Dev | [Kling 4.5 Preview（45s）](https://x.com/Jiro_Dev/status/2131396632856101076) |
| K45-204 | `excerpt` | `zh` | 45s | 16:9 | @esrhengwu | [Kling4.5 2（45s）](https://x.com/esrhengwu/status/2132516595692167409) |
