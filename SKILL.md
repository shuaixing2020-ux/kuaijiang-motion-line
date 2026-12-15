---
name: kuaijiang-motion-line
description: 竖屏动效片生产线——60–80 秒 9:16，三种模式（A 有声讲解 / B 纯动效卡点 / C 纯文字动效），六种爆款视频方向（实测复现 / 清单判据 / 算账 / 行业判断 / 三刀对比 / 发布快讯），默认「批注体」视觉（墨黑纸白 + 一个信号红，圈划贴证五版式）。含事实底稿、钩子引擎 H1–H6、爆款结构 C01–C14、反重复与 AI 句式闸门、情绪分档 E1–E4、批注动效 N01–N08、爆炸预算校验。文案按视频号推荐机制（收藏>转发>评论）收口，导出后按技术/画面/声音三项验收。用于「竖屏讲解片」「爆款口播片」「版本更新宣传片」「突发快讯片」「发布会解读短视频」「动效图解视频」「卡点弹出动效片」「纯文字动效视频」「视频号短视频文案」「小号冷启动涨粉片」。
---

<!-- compiled: asc-ir 0.3 by hand | rule ids stable，引用时用 P/R/F/S 编号 -->

# 快讲 · 竖屏动效片生产线

<!-- CONTRACT: 本文是指令规范。用户要方案/文案/大纲时只产出对应交付物并引用规则编号，不要直接开工渲染。 -->

## GOAL

```asc
GOAL 用一条发布信息，做出 60–80 秒、钩子 3 秒内出现、结尾可被转发的 9:16 竖屏动效片
```

## SAFETY

```asc
MUST_NOT 全屏压暗素材（opacity<1 / 全屏 scrim / 上下 fade / 调色层） // S01
MUST_NOT 同一段视频或同一套字效连用两次 // S02
MUST_NOT 前 3 秒客套（大家好/我是/话不多说） // S03
MUST_NOT 口播稿导流（加微信/扫码/私信我/评论区扣1/点赞过千更新） // S04
MUST_NOT 编造数字、把媒体转述截图当官方原图 // S05
MUST_NOT AI 画面与数字人不标「AI 生成」（须在前 5 秒） // S06
MUST_NOT 模式 B/C 输出字幕轨或 .srt（纯动效片没有第二层文字） // S07
MUST_NOT 用科技风素材堆一屏（代码雨/电路板/主板/绿字终端/镜片反光），也不要整集用「光晕 + 渐变 + 科技蓝」的 AI 讲解片默认长相 // S08
MUST_NOT 让首屏常显层不淡出（会压在新屏与满屏视频之上，片尾露出残影） // S09
MUST_NOT 把爆炸动效当背景铺满（无信息落点、连续空炸） // S10
MUST_NOT 每秒 ≥3 次全屏亮度剧变（白闪间隔 ≥0.5 s） // S11
```

## POLICY

```asc
P01 MUST 先定模式 A|B|C（未指定则 A），再按 references/video-directions.md 选方向，再做任何素材与文案
    MUST 冷启动号（粉丝 <1 万 / 新号）默认方向 05 实测复现 或 04 清单判据；方向 01 发布快讯只在「比大号早、或有官方一手渠道」时用
P02 MUST 一条只讲一件事，30–90 秒甜区；>90 秒每 20–30 秒补一个可存物
P03 MUST 每个数字给来源 URL，落片尾脚注
P04 MUST 第 1 句点名对手或痛点，可用「好家伙，X 的对手来了」句式
P05 MUST 中段一张可整屏截图的可存卡片（清单/判据/对照表）
P06 MUST 结尾一句具名转发理由（转给那个…的人）+ 一个开放提问
P07 MUST 文案写完先跑 lint_copy.py，红线 0 才进画面
P08 MUST 场景起点 = 旁白起点（A 模式）｜= 拍点（B/C 模式）；先定 BPM 与 drop 帧再排屏
P09 MUST 一屏字效只用一套主角，弹入在下一拍前结束（126 BPM → 0.476 s）
P10 MUST 一集至少覆盖 4 种批注语义（N01–N08，见 references/annotated-style.md）；禁止纯装饰动效
     MUST 旧口径「一集至少 5 套字效」仍适用于 B 模式（纯动效卡点，5 套以上轮换）；C 模式 8 套以上
P11 MUST 配色同一集只许一套：批注体 ink #0F0E0C / paper #EFE9DC / signal #E8452C / 荧光黄 #F5D547；科技风变体（方向 01）才用 ember #FF5A3C / cyan #3CE0FF / gold #FFC53D
     MUST 单屏信号红 ≤8% 面积、荧光黄 ≤6%；纸场上的长句用墨色，红只写 2–4 字判词
P12 MUST 字号按最长行自动收缩，一屏 ≤3 行，最小 64px
P13 MUST 素材切片：每屏一段独立文件，ffmpeg -ss -t -an -crf 19
P14 MUST BGM 自己让位（A 模式 sidechain）｜B/C 模式 −14 LUFS 顶起来
P15 MAY 用官方原图/原片做窗口内容；B/C 模式优先暗底实拍做满屏底片
P16 MUST 素材多样性：一集 ≥8 段不同源片，同类场景（霓虹/人群/车/火焰）不超过 2 段
P17 MUST 开场三屏炸裂：认知否定 → 三连否定 → 反转揭晓，6 秒内完成
P18 MUST 重点词重音：数字与反转词字号 ≥1.4 倍或换色，配音同步重读
P19 MUST 情绪剧变只放指定的一小段（≤3 秒），前后保持单一情绪，别全片飘
P20 MUST 口径可核：口播说「50+ 底片 / 100+ 字效 / 482 转场」时，工程内实际 ≥8 段底片、18 套字效、3 类转场
P21 MUST 每个切点交代「从哪来」：爆点/整屏位移/甩镜/抓取入画/撕裂/字心 iris/宫格/情绪条拉满，八选一，相邻切点不重复
P22 MUST 字效进场后补落定动作（余震/余波/呼吸/高光扫），字不能落到位就静止
P23 MUST 字效起点 = 切点 + 0.10~0.12 s，让转场先收干净再出字
P24 MUST 多屏编排 ≥3 处画中画，且画中画与主屏不同源
P25 MUST 立体切片转场在同一集里换轴换向（上/右/下/左），不得六次同向
P26 MUST 讲开源项目的屏，画面必须是该项目真实在做的事，并在屏内脚注出处与星数
P27 MUST 发布快讯先填事实底稿：版本全名、日期、训练/供应主体、渠道、调用名、价格、基准、测试口径，每项带官方 URL
P28 MUST 爆炸只落在信息点；一集 ≤5 次、单次 ≤0.6 s；突发条 ≤1 次、只在前 3 秒；白闪 ≤5 次、单次 ≤0.12 s、间隔 ≥0.5 s
P29 MUST 发布快讯区分官方口径与判断：没有同口径基线不写涨幅；联合训练不写成对半，API 价格不变不扩大到全部模型
P30 MUST 写文案前先选爆款结构（C01–C10）并选一套主结构：先看同题材近 7 天高完播文案，归结构、不抄句（R28）
P31 MUST 反重复：序号模板全片 ≤1 次、口水词 0 次、四字连续重复 ≤3 次（R29）
P32 MUST 情绪按题材分档 E1–E4，一集一档；科普档（E2）不靠音量做情绪（R30）
P33 MUST 小号文案先选钩子引擎 H1–H6（references/copy-viral-playbook.md 2.6），钩子必须带数字或具名对象
P34 MUST 版式 12 屏内至少用 4 种（L1–L5），不得连续 3 屏同版式；底部 1330 以下不留空
P35 MUST 交付三件套：转发台词（可直接贴给同事的一句话）、站队提问（两边都要付代价）、人设口吻卡
P36 MUST 同系列异构：常量（配色/字体/识别音/收口句）不动，变量（主结构 C11–C14、版式组合、主批注动效）每期换
```

## RULES

```asc
RULE R01 定模式
    WHEN 用户说「不要口播/只要动效/文字弹出卡点」 THEN MODE = B
    WHEN 用户说「不配字幕/纯文字动效/字即画面」     THEN MODE = C
    WHEN 用户要「有人讲」                           THEN MODE = A
    ELSE MODE = A

RULE R02 素材去重
    WHEN 同一 src 在成片被引用 >1 次
    THEN 切片重排；源片不够长 → 降 data-playback-rate 或换素材
    VERIFY scripts/check_material_reuse.py → 必须 PASS

RULE R03 黑场
    WHEN 视频片段 data-duration < 宿主 data-duration
    THEN 延长片段或降速；VERIFY blackdetect 命中 0 段

RULE R04 补间抢帧
    WHEN 同一元素有第二段 fromTo
    THEN 必加 immediateRender:false；VERIFY 抽帧看 0 秒是否已到终值

RULE R05 扫描线/闪白
    WHEN 补间是「可见 → 不可见」
    THEN 拆成 tl.set(hidden) + tl.to(visible) + tl.to(hidden)
    WHY fromTo 的 from 值在 paused timeline 创建时立即渲染

RULE R06 发光
    WHEN 需要光晕
    THEN 用 text-shadow 或线性渐变；radial-gradient 全片 ≤20 个
    WHY ≥28 个同类元素会让采集层前半段发黑（lint: composition_heavy_overlay_count_high）

RULE R07 层叠
    WHEN 给文字层设 z-index
    THEN 只用正向 1/2/3，不用 -1（无 stacking context 时负值直接消失）

RULE R08 亮背景可读性
    WHEN 底片不压暗且文字压亮部
    THEN -webkit-text-stroke 1.4px rgba(2,6,14,.55) + 5 层深色 text-shadow
    MUST_NOT 用全屏压暗解决（见 S01）

RULE R09 长定格
    WHEN 单镜头静止 >5 秒
    THEN 补 1→1.03 缓推，ease:"none" 覆盖整段

RULE R10 声音
    WHEN MODE = A THEN 旁白归一 −16 LUFS、真峰值 ≤−1 dB、BGM sidechain 压 6–8 dB
    WHEN MODE = B|C THEN BGM −14 LUFS、真峰值 ≤−1 dB、无 sidechain、卡 drop

RULE R11 交付
    WHEN 导出完成
    THEN 技术 + 画面 + 声音三项各记一单；未人工听辨不得写「听感通过」

RULE R12 字效参数
    WHEN 用字典生成字效
    THEN 参数平铺写进 tl.from(sel,{...},t)，不得包成 {from:{...},dur:...}
    MUST 生成器 assert 字效名在白名单内（拼错会输出 {None}，整段脚本 ReferenceError）

RULE R13 首屏层
    WHEN 首屏用常显类（.s1base）
    THEN 屏末同样淡出，与其他屏一样进 timeline
    WHY 常显层文字会盖在后续满屏视频之上，尾帧出现「幽灵字」

RULE R14 转场闭合
    WHEN 用扩张型遮罩（clip-path circle / 光条）
    THEN 扩张后必须收缩回 0 并 tl.set 复位
    VERIFY 抽帧看切换后 0.5 秒画面是否已恢复

RULE R15 字体
    WHEN 用系统中文字体
    THEN font-family 取 PingFang SC / Hiragino Sans GB，并写 @font-face src:local(...) 声明
    MUST_NOT 内嵌 >2 MB 的 otf（会被拒内联，且 OTS 解析失败字体直接失效）

RULE R16 字号自适应
    WHEN 一屏多行
    THEN avail=820，中文权重 1.0、拉丁 0.62，行内 nowrap，逐行递减 0.86
    WHY 按字符数平均会让「中文+英文」行溢出，尾字被裁

RULE R17 渲染自检
    WHEN lint 通过
    THEN 必跑 scripts/probe_timeline.cjs 查 __timelines 注册、补间数、目标 opacity、pageerror
    MUST 每个抽样时刻只有一个屏幕可见（多屏同时可见＝补间漏写淡出）

RULE R18 转场层序
    WHEN 有常驻转场层
    THEN 屏幕 3 / 文字 4 / HUD 6 / 转场 8–9，只用正值

RULE R19 逐屏转场
    WHEN 用逐屏机制替代常驻转场层
    THEN trans() 入口先把 ps/ns 拼成 "#sXX"，再按机制分支
    MUST_NOT 只改 zIndex 不改 opacity（会多屏叠加成灰雾）
    VERIFY probe_timeline.cjs 每个抽样时刻只有一个屏幕可见

RULE R20 clip 补间
    WHEN 对屏或元素 tween clip-path circle
    THEN 半径与圆心全用 px，禁用 % 与 px 混写
    WHY 混写时 GSAP 不补间、直接跳终值

RULE R21 上层滑走
    WHEN 转场需要两屏同向位移
    THEN 新屏先 opacity:1 铺满，只让旧屏 zIndex:4 后位移退出
    MUST_NOT 双屏反向移动（会露黑缝）

RULE R22 3D 翻片
    WHEN 屏做 rotateX/rotateY 翻入
    THEN 不复位 transformPerspective，只复位 transformOrigin
    MUST 视频 data-start 比屏起点早 0.5s（data-duration = d+0.55）
    WHY 否则翻片到位那一刻是黑帧

RULE R23 画中画时长
    WHEN 屏内有画中画
    THEN data-duration ≥ 屏时长 + 0.4
    MUST 位置避开该布局的文字带（band 206–500 / hero 760–1100 / card 470–1430）

RULE R24 TTS 指令文本零编号
    WHEN 调 text_to_audio_plus 生成口播
    THEN 指令区只写「角色一句话 + 语气 + 停顿秒数」，正文用纯文本按行给，不编号、不计数
    MUST_NOT 用「一、二、三……」或「第 1 句」给句子编号（TTS 会把序号念成正文）
    MUST_NOT 在指令区写「22 句」「逐句朗读下面 N 句」这类数量词
    WHY 每句之间的 0.2–0.4s 停顿本身就会读出孤立短音，事后无法静音切净
    CHECK 生成后先 solo 听首 1s，再用 silencedetect n=-34dB:d=0.10 扫全片，无孤立短音节才算过

RULE R25 爆炸预算与落点
    WHEN 用突发/爆炸动效
    THEN 只在版本揭晓、数字落点、结论反转处用；一集 ≤5 次、单次 ≤0.6 s；突发条 ≤1 次、只在前 3 秒
    MUST 每次爆炸在 cues.json 写 info；不许空炸（S10）
    VERIFY python3 scripts/check_fx_budget.py cues.json → PASS

RULE R26 爆炸闭合与层序
    WHEN 用星芒/冲击波/碎片/速度线/震屏
    THEN 爆炸背层在当前屏内、文字下方；白闪/速度线放宿主 z-index 7，转场保持 8–9
    MUST 末尾 tl.set 复位（opacity:0、scale:0、x/y:0、filter:none）；震屏层单独包一层，不与 1→1.03 缓推抢 transform
    MUST 白闪 ≤5 次、单次 ≤0.12 s、间隔 ≥0.5 s；禁止每秒 ≥3 次全屏亮度剧变（S11）

RULE R27 发布快讯事实底稿
    WHEN 方向 = 发布快讯/版本更新
    THEN 先填 facts 表（版本全名、日期、训练/供应主体、渠道、调用名、价格、基准、测试框架），每项带官方 URL
    MUST_NOT 写官方未给出的涨幅；不把联合训练写成对半；不把不同 benchmark 版本直接相减（P29）
    CHECK lint_copy.py + 人工对照官方更新日志；抽帧看脚注有测试口径

RULE R28 爆款结构采集
    WHEN 开始写文案
    THEN 按题材在 references/copy-viral-playbook.md 选 1 个主结构 + 2 个单屏手法
    MUST 看过同题材近 7 天至少 5 条高完播文案，只取节奏与信息落点，不取原句
    MUST_NOT 两套主结构混用，也不许把参考片的句子换个产品名直接用

RULE R29 反重复闸门
    WHEN 文案初稿完成
    THEN 跑 scripts/check_copy_repeat.py → PASS
    MUST 序号模板（第 N 刀 / 第 N 个 / 第 N 步）全片 ≤1 次；并列三组数字改用轮换开场
    MUST 口水词（砍一刀 / 封神 / 王炸 / 吊打 / 遥遥领先 …）出现 0 次
    MUST_NOT 四字连续重复出现 4 次以上、五字连续重复出现 3 次以上
    WHY 同一句式三遍，观众开始跳读；重复在配音阶段才发现要重录整段

RULE R30 情绪分档
    WHEN 定旁白情绪
    THEN 先按题材选档：E1 快讯炸裂 / E2 参数科普 / E3 实测纪实 / E4 判断观点（references/voice-emotion.md）
    MUST 一集只用一档；峰值点 1–2 处、每处 ≤3 秒，之后回基线（P19）
    MUST 情绪只用语速、重音位置、停顿长度、音高走向四个旋钮，一次只动两个
    MUST_NOT 靠压低音量或拖长气口做「有分量」——响度归一后只剩语速不对，听起来像换了个人
    CHECK 分镜表必须有「情绪」列；人工听辨换气处不抽气、数字咬清、峰值只在该激动处

RULE R31 口播与 BGM 的平衡
    WHEN MODE = A
    THEN BGM 只当地板：口播段 −27 ~ −29 LUFS，比旁白低 10–12 dB
    MUST 旁白停 ≥0.3 秒时 BGM 在 0.2 秒内抬 2–3 dB，上限 −20 LUFS，旁白一起立刻压回
    MUST 闪避按档位给参数：E1 threshold .05 / ratio 7；E2–E4 threshold .06 / ratio 4.5 / attack 6 / release 260
    MUST_NOT 用「把 BGM 开大」替代留白设计

RULE R32 批注体语法
    WHEN 用批注体（默认风格）
    THEN 每个主效对应 N01–N08 之一：圈出/划掉改写/墨渗/胶带贴证/账单打印/数字出血/小字放大镜/停拍
    MUST 判断屏墨场、证据屏纸场交替；屏间用翻页或墨渗擦除，不用白闪
    MUST 爆炸默认 1 次（EX07 或 EX01），其余默认关闭；N07 的局部压暗随镜头退出，不留常驻暗角
    VERIFY 分镜表「批注」列每屏都有编号；check_fx_budget.py PASS

RULE R33 版式多样性
    WHEN 排分镜
    THEN 12 屏内 ≥4 种版式（L1 居中判词 / L2 数字出血 / L3 证据台面 / L4 账单对账 / L5 竖排金句）
    MUST_NOT 连续 3 屏同版式；底部 1330 以下放进度/页码/墨线，不许空着
    VERIFY python3 scripts/check_layout_variety.py 分镜表.md → PASS

RULE R34 声音拟物
    WHEN 用批注体
    THEN SFX 换笔划/撕胶带/小票打印/翻页；合成 impact 只在 N08 落地用一次
    MUST 人声层与 E1–E4 档位不变（R30）；不靠音效数量堆冲击

RULE R35 AI 句式与序号模板
    WHEN 写判词或并列数字
    THEN 「不是 A，是 B」全片 ≤1 次；「第 N 刀 / 第 N 个 / 第 N 步」全片 ≤1 次
    MUST 判词换用「A 和 B 是两件事 / 真正该看的是 B / A 只是入场券」三种写法
    VERIFY python3 scripts/check_copy_repeat.py → PASS
```

## FLOW

```asc
FLOW F01 全流程
    SELECT MODE per R01
    ASK 比例时长 / 声音策略 / 素材权限 / 事实口径（一次问完，P01）
    STEP 1 方向 + 事实底稿 → P27 → 选爆款结构（P30/R28）→ 选钩子引擎（P33）→ 文案 → P04 P05 P06 → 情绪分档（P32/R30）
           → lint_copy.py（P07）→ check_copy_repeat.py（P31/R29/R35）→ check_voice.py（P33/P35）
    STEP 2 素材 → 官方优先（P15）→ 切片（P13）
    STEP 3 工程 → 9:16 宿主 + N 场景，时间轴按 P08；版式按 L1–L5 排（R33）→ check_layout_variety.py
    STEP 4 字效/爆炸 → 按 N01–N08 语义选（R32/P10）；爆炸按 explosion-fx 排（P28）并跑 check_fx_budget.py
    STEP 5 配音   IF MODE == A → 音色锚 + 分段生成 + 档位情绪指令（R30）→ −16 LUFS
    STEP 6 混音   IF MODE == A → build_audio_bed.py（闪避按档位，R31）
                  IF MODE == B|C → 单轨 −14 LUFS
    STEP 7 自检 → lint-project（0 error）→ probe_timeline.cjs（三查：注册/可见屏/pageerror）
                  → snapshot 抽 8–12 帧 → check_material_reuse.py → check_fx_budget.py（爆炸预算）
                  → check_layout_variety.py（版式 ≥4 种）→ check_voice.py（钩子/判词）
    STEP 8 导出（audio:required）→ 三项验收（qa.md）
    STEP 9 交付 → 成片 + 验收页 + 转发台词 + 站队提问 + 人设口吻卡
    OUTPUT 成片 + 验收记录 // TERMINAL
```

## TOOLS

```asc
TOOL lint_copy        PATH scripts/lint_copy.py            USE 文案闸门，红线 0
TOOL split_text       PATH scripts/split_text.py           USE 文案→字级 span + 建议字号
TOOL check_reuse      PATH scripts/check_material_reuse.py USE 素材复用闸门
TOOL build_audio_bed  PATH scripts/build_audio_bed.py      USE BGM 闪避 + 母带
TOOL normalize_lufs   PATH scripts/normalize_lufs.py       USE 批量响度归一
TOOL check_delivery   PATH scripts/check_delivery.sh       USE 黑场/响度/语音窗口体检
TOOL lint_skill       PATH scripts/lint_skill.py           USE 本 skill 自身的确定性 Guard
TOOL probe_timeline   PATH scripts/probe_timeline.cjs      USE 真浏览器探针：timeline 是否注册、每时刻可见屏、页面错误
TOOL check_fx_budget  PATH scripts/check_fx_budget.py      USE 爆炸预算校验：次数/时长/白闪间隔/突发位次/拍点
TOOL check_repeat     PATH scripts/check_copy_repeat.py    USE 反重复闸门：序号模板/口水词/4-gram/AI 句式
TOOL check_voice      PATH scripts/check_voice.py          USE 钩子带数字或具名、判词存在、屏字数、转发台词
TOOL check_layout     PATH scripts/check_layout_variety.py USE 版式多样性：≥4 种、不连 3 屏同版
```

## KNOWLEDGE

```asc
KNOWLEDGE K01 references/script-structure.md      钩子/三刀/金句写法
KNOWLEDGE K02 references/wechat-channels.md       推荐机制→文案动作、交付前 12 问
KNOWLEDGE K03 references/scene-authoring.md       clip 计时契约、补间规范、安全区
KNOWLEDGE K04 references/motion-effects.md        B 模式：不压暗、窗口/转场、切片去重
KNOWLEDGE K05 references/text-motion-library.md   12 套字效 + 轮换纪律
KNOWLEDGE K06 references/voiceover.md             音色锚、情绪指令、响度归一
KNOWLEDGE K07 references/bgm.md                   BGM 生成、闪避参数、无旁白版
KNOWLEDGE K08 references/qa.md                    三项验收与故障对照
KNOWLEDGE K09 references/transition-recipes.md    3 类转场层 + 9 种逐屏机制（含 3D 立体切片四变体）、立体旋转画中画、素材剧情对应表、逐屏转场的坑、开源对照（482/90+）
KNOWLEDGE K10 references/video-directions.md      六种爆款视频方向 + 发布快讯事实底稿 + DeepSeek 1214 示例
KNOWLEDGE K11 references/explosion-fx.md          EX01–EX08 突发爆炸动效 + 闭合纪律 + 音效分层 + cues 校验
KNOWLEDGE K12 references/voice-emotion.md         E1–E4 情绪分档、峰值点、BGM 让位与闪避参数
KNOWLEDGE K13 references/copy-viral-playbook.md   C01–C14 爆款结构库、H1–H6 钩子引擎、小号三优势、转发台词/站队提问/人设口吻卡、反重复纪律
KNOWLEDGE K14 references/annotated-style.md       批注体：ink/paper/signal 三常量、三声部字体、L1–L5 版式、N01–N08 批注动效、纸纹与拟物音
```

## 模式差异

| 项 | A 有声讲解片 | B 纯动效卡点片 | C 纯文字动效片 |
| --- | --- | --- | --- |
| 开场 | 3 秒钩子一句 + 一个钩子引擎 H1–H6 | 三屏炸裂 6 秒 | 大字直接砸 |
| 版式 | L1–L5 ≥4 种，不连 3 屏同版 | 满屏底片为主，版式 3 种起 | 字即版式，8 套以上轮换 |
| 声音 | 旁白 + BGM 闪避 | 只 BGM，卡拍 | 只 BGM，卡拍 |
| 字幕 | 可选 srt | **不生成** | **不生成** |
| 画面 | 证据台面（截图斜贴）+ 判断屏 | 满屏原片 + 窗口 | 底片极简，字是主角 |
| 字效 | 语义覆盖 4 种（N01–N08） | 5 套以上轮换 | 8 套以上轮换，字可占屏 70% |
| 时长 | 60–80 s | 60–80 s | 25–45 s（字多，别拖） |
| 情绪 | E1–E4 按题材选，峰值 1–2 处 | 靠 BGM 与字效，旁白不参与 | 靠字效节奏，无旁白 |

## 视频方向

方向是模式之上的一层选题判断，不新增第四种模式。先定模式，再按 [video-directions.md](references/video-directions.md) 选一个方向；发布/版本更新必须先填事实底稿。**冷启动号（粉丝 <1 万）默认 05 / 04，01 只在抢得到时间差时用**（P01）。

| 方向 | 切口 | 主模式 | 必须带的证据 | 画面抓手 | 谁该用 |
| --- | --- | --- | --- | --- | --- |
| 05 实测复现 | 先给结果，再给过程 | A / B | 真实跑测记录 | 录屏 + 结果卡 | 冷启动默认 |
| 04 清单判据 | 什么人该用、什么人先别用 | A / C | 能力边界与前提 | 可整屏截图清单 | 冷启动默认 |
| 03 算账 | 把价格 / 成本 / 时间换算成钱 | A | 可复算的算式 | 价格尺 / 算式卡 | 有真实单价时 |
| 06 行业判断 | 从一个参数升到行业变化 | A | 一条官方证据 | 判断句 + 来源脚注 | 已有稳定观众 |
| 02 三刀对比 | 同一维度切三刀 | A | 同口径三组数字 | 对照条 / 基准线 | 有同口径基线 |
| 01 发布快讯 · 突发爆炸 | 把更新日志第一行做成「突发」 | A / B | 事实底稿 + 官方 URL | 突发条、版本号爆点 | 抢得到时间差 |

发布快讯的完整落地见 [examples/deepseek-1214/](examples/deepseek-1214/README.md)：模式 A、72 秒、120 BPM、官方事实底稿、逐镜文案、分镜时间轴、素材清单与爆炸预算。

## 硬规则速查

1. `data-duration` 必须 ≥ 宿主时长，少 0.2 s 就是黑边（R03）。
2. 同元素二次补间加 `immediateRender:false`（R04）。
3. 渐变挂动画层，不挂父容器（父级 `background-clip:text` 会让子层提前显形）。
4. 补间选择器写完 grep 一次类名，写错不报错只失效。
5. 导出走工程导出链路，不用渲染器自带 render 子命令。
6. 深色底在淡入淡出时会被 blackdetect 误判，看中帧判性质。
7. 字效名写错不会报错，只会让 `window.__timelines` 消失——lint 过了也要跑 probe（R12/R17）。
8. 转场遮罩扩了不收，整片就是一张纯色海报（R14）。
9. 一屏多行必做字号递减，否则第二行比第一行还宽（R16）。
10. `trans()` 里选择器漏 `#`，GSAP 不报错、转场全失效（R19）。
11. `clip-path` 半径写 `%` 就跳终值，必须 px（R20）。
12. 转场用的 `#hand` 形变层末尾必须淡出，否则亮点留一整集（R14）。
13. 爆炸只给信息点：≤5 次/集、单次 ≤0.6 s；突发条 ≤1 次、只在前 3 秒。
14. 白闪 ≤5 次、单次 ≤0.12 s、间隔 ≥0.5 s；每秒 ≥3 次全屏亮度剧变直接判废（S11）。
15. 爆炸背层在当前屏内、文字下方；白闪/速度线在宿主 z-index 7；所有爆炸层末尾 `tl.set` 复位。
16. 发布快讯没有同口径基线就不写涨幅；「联合训练」不写成「对半分」；测试框架和私有集口径必须上屏。
17. 序号模板全片 ≤1 次，并列数字换开场词；口水词 0 次（`check_copy_repeat.py`）。
18. 一集一档情绪，峰值 1–2 处；「有分量」靠重音和停顿，不靠压低音量（R30）。
19. 旁白停 0.3 秒以上，BGM 才抬 2–3 dB 补气口，抬完立刻压回（R31）。
20. 冷启动号别从 01 起手：05 实测 / 04 清单才是小号的非对称优势（P01）。
21. 「不是 A，是 B」全片 ≤1 次，「第 N 刀」同样 ≤1 次；判词换三种写法（R35）。
22. 12 屏至少 4 种版式，不连 3 屏同版；底部 1330 以下放页码/墨线，别空着（R33）。
23. 钩子必须带数字或具名对象；转发台词是可以直接贴给同事的一句话，不是「转给那个…的人」这条指令（P33/P35）。
24. 批注体：判断屏墨场、证据屏纸场，一屏一个信号红；爆炸默认只留 1 次（R32）。
