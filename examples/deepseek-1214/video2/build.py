#!/usr/bin/env python3
"""生成 video2 的 index.html：15 屏 / 参数科普带梗版。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
cues = json.loads((ROOT / "cues.json").read_text(encoding="utf-8"))
TOTAL = cues["total"]
SC = {s["id"]: s for s in cues["screens"]}
ORDER = [s["id"] for s in cues["screens"]]

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#05070f}
@font-face{font-family:"PingFang SC";src:local("PingFang SC")}
@font-face{font-family:"Hiragino Sans GB";src:local("Hiragino Sans GB")}
body{font-family:"PingFang SC","Hiragino Sans GB",sans-serif;color:#eef3ff}
@font-face{font-family:"SF Mono";src:local("SF Mono")}
#main{position:relative;width:1080px;height:1920px;overflow:hidden;background:#05070f}
.scr{position:absolute;inset:0;opacity:0;z-index:3;overflow:hidden;will-change:transform}
.bg{position:absolute;inset:0}
.grid{position:absolute;inset:0;opacity:.10;
  background-image:linear-gradient(rgba(120,180,255,.18) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(120,180,255,.18) 1px,transparent 1px);
  background-size:72px 72px}
.inner{position:absolute;inset:0;z-index:4}
.hud{position:absolute;left:72px;right:72px;top:172px;height:44px;z-index:8;
  display:flex;justify-content:space-between;align-items:center;
  font-size:26px;font-weight:600;letter-spacing:.14em;color:rgba(214,228,250,.72)}
.hud b{color:#3CE0FF}
.aigen{border:1px solid rgba(220,235,255,.4);border-radius:6px;padding:5px 12px;font-size:20px;letter-spacing:.1em}
.kicker{position:absolute;left:72px;top:262px;font-size:28px;font-weight:600;letter-spacing:.12em;color:#93aacd}
.kicker b{color:#3CE0FF}
.big{position:absolute;left:72px;right:72px;font-size:100px;font-weight:800;line-height:1.16;letter-spacing:-2px}
.mono{font-family:"SF Mono",ui-monospace,Menlo,monospace}
.chip{display:inline-block;padding:12px 24px;border-radius:999px;border:1px solid rgba(120,170,255,.34);
  background:rgba(20,32,54,.72);font-size:26px;color:#cfe0ff;margin:0 12px 14px 0}
.chip.on{border-color:rgba(60,224,255,.6);color:#fff;background:rgba(20,60,90,.8)}
.foot{position:absolute;left:72px;right:72px;bottom:196px;font-size:27px;line-height:1.6;color:#8ea6c9}
.src{position:absolute;left:72px;right:72px;bottom:142px;font-size:25px;line-height:1.5;color:#5f7799}
.pip{position:absolute;border-radius:16px;overflow:hidden;border:1px solid rgba(140,180,255,.25);
  box-shadow:0 24px 60px rgba(0,0,0,.62)}
.pip img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 0%}
.pip .tag{position:absolute;z-index:9;left:0;top:0;background:rgba(6,12,22,.86);color:#9fd7ff;
  font-size:17px;letter-spacing:.1em;padding:6px 12px;border-bottom-right-radius:10px}
.rv{opacity:0}
.ch{display:inline-block;will-change:transform,opacity}
.ember{color:#FF5A3C}.cyan{color:#3CE0FF}.gold{color:#FFC53D}
.dim{color:#8ea6c9}
/* 爆炸 */
.boom{position:absolute;z-index:5;pointer-events:none;opacity:0}
.boom i{position:absolute;left:50%;top:50%;width:6px;height:300px;margin-left:-3px;margin-top:-150px;
  background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,220,180,.9),rgba(255,255,255,0));
  transform-origin:50% 50%;opacity:0}
.ring{position:absolute;border-radius:50%;border:2px solid rgba(160,220,255,.55);opacity:0;z-index:5}
/* S1 */
.s1-num{position:absolute;left:66px;top:470px;font-size:300px;font-weight:800;letter-spacing:-16px;
  line-height:.92;color:#fff;text-shadow:0 0 80px rgba(60,224,255,.28)}
.s1-num span{font-size:150px;color:#3CE0FF;letter-spacing:-6px}
.s1-hand{position:absolute;left:76px;top:880px;font-size:60px;font-weight:700;color:#dfe9fb}
.s1-hand b{font-size:112px;color:#FF5A3C;font-family:"SF Mono",monospace;letter-spacing:-4px}
.s1-sub{position:absolute;left:78px;top:1050px;font-size:32px;color:#93aacd;letter-spacing:.04em}
/* S2 */
.s2-date{position:absolute;left:70px;top:500px;font-size:132px;font-weight:700;letter-spacing:-6px;color:#fff}
.s2-date em{color:#3CE0FF;font-style:normal}
.s2-ver{position:absolute;left:76px;top:690px;font-size:46px;color:#cfe0ff;letter-spacing:.02em}
.s2-chips{position:absolute;left:70px;top:830px}
/* S3 */
.s3-title{position:absolute;left:72px;top:400px;font-size:96px;font-weight:800;letter-spacing:-2px}
.s3-stack{position:absolute;left:72px;top:600px;width:300px}
.s3-stack .lay{height:10px;margin-bottom:5px;border-radius:3px;
  background:linear-gradient(90deg,rgba(60,224,255,.85),rgba(60,224,255,.28))}
.s3-stack .lay.dec{background:linear-gradient(90deg,rgba(255,197,61,.9),rgba(255,197,61,.3))}
.s3-lab{position:absolute;left:72px;top:1260px;font-size:30px;color:#cfe0ff;line-height:1.7}
.s3-grid{position:absolute;right:70px;top:610px;width:520px;display:grid;
  grid-template-columns:repeat(20,1fr);gap:5px}
.s3-grid i{width:100%;padding-top:100%;border-radius:3px;background:rgba(90,120,170,.28)}
.s3-grid i.on{background:#FFC53D;box-shadow:0 0 16px rgba(255,197,61,.8)}
.s3-note{position:absolute;right:70px;top:1090px;width:520px;font-size:26px;color:#93aacd;text-align:right;line-height:1.6}
/* S4 */
.s4-line{position:absolute;left:72px;right:72px;top:430px;font-size:110px;font-weight:800;letter-spacing:-2px}
.s4-bars{position:absolute;left:72px;right:72px;top:700px}
.s4-row{margin-bottom:56px}
.s4-row .t{font-size:26px;color:#93aacd;letter-spacing:.08em}
.s4-row .track{margin-top:12px;height:34px;border-radius:8px;background:rgba(80,110,160,.2);overflow:hidden}
.s4-row .fill{height:100%;border-radius:8px;transform-origin:0 50%}
.s4-row .fill.big{background:linear-gradient(90deg,#2a4b78,#4d7fb8)}
.s4-row .fill.sm{background:linear-gradient(90deg,#FF5A3C,#FFC53D)}
.s4-row .v{margin-top:10px;font-size:34px;font-weight:700;color:#fff}
/* S5 */
.s5-rule{position:absolute;left:72px;right:72px;top:640px}
.s5-rule .bar{height:56px;border-radius:10px;background:rgba(60,224,255,.16);
  border:1px solid rgba(60,224,255,.5);position:relative;overflow:hidden}
.s5-rule .bar i{position:absolute;inset:0;background:linear-gradient(90deg,rgba(60,224,255,.75),rgba(60,224,255,.2));transform-origin:0 50%}
.s5-rule .lab{display:flex;justify-content:space-between;margin-top:14px;font-size:24px;color:#93aacd}
.s5-cube{position:absolute;left:80px;top:880px;width:120px;height:120px;border-radius:10px;
  border:1px solid rgba(255,197,61,.7);background:rgba(255,197,61,.16)}
.s5-cubelab{position:absolute;left:230px;top:900px;font-size:30px;color:#FFC53D;font-weight:700;line-height:1.5}
/* 数字屏 */
.numwrap{position:absolute;left:72px;right:72px;top:520px}
.numbench{font-family:"SF Mono",monospace;font-size:44px;color:#9fd7ff;letter-spacing:-1px}
.bignum{font-family:"SF Mono",monospace;font-size:300px;font-weight:700;line-height:1;letter-spacing:-14px;color:#fff;
  text-shadow:0 0 90px rgba(60,224,255,.3)}
.numunit{font-size:56px;color:#8ea6c9;letter-spacing:0}
/* S8 卡片 */
.card{position:absolute;left:56px;right:56px;top:300px;border-radius:22px;
  background:linear-gradient(180deg,rgba(16,28,48,.96),rgba(10,16,30,.96));
  border:1px solid rgba(120,170,255,.28);box-shadow:0 30px 80px rgba(0,0,0,.62);padding:44px 40px}
.card h3{font-size:30px;letter-spacing:.1em;color:#9fd7ff;font-weight:600}
.card .row{display:flex;justify-content:space-between;align-items:baseline;
  padding:26px 0;border-bottom:1px dashed rgba(120,170,255,.2)}
.card .row:last-child{border-bottom:none}
.card .row .k{font-size:30px;color:#dfe9fb}
.card .row .v{font-family:"SF Mono",monospace;font-size:52px;font-weight:700;color:#fff}
.card .row .v.g{color:#FFC53D}
/* S9 */
.chipcard{position:absolute;width:420px;height:420px;border-radius:26px;display:flex;
  flex-direction:column;justify-content:center;align-items:center;text-align:center;
  border:1px solid rgba(140,180,255,.3);background:rgba(14,24,42,.92)}
.chipcard .nm{font-family:"SF Mono",monospace;font-size:44px;font-weight:700;letter-spacing:-1px}
.chipcard .sub{font-size:24px;color:#8ea6c9;margin-top:14px;letter-spacing:.1em}
.chipcard.nv{border-color:rgba(118,185,0,.5)} .chipcard.nv .nm{color:#9ee04a}
.chipcard.as{border-color:rgba(255,90,60,.5)} .chipcard.as .nm{color:#FF8A6B}
.plus{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:90px;color:#FFC53D;font-weight:700}
.stamp{position:absolute;padding:10px 26px;border:6px solid #FF5A3C;color:#FF5A3C;
  font-size:64px;font-weight:900;letter-spacing:.1em;border-radius:12px;transform:rotate(-8deg);opacity:0}
/* S10 */
.flow{position:absolute;left:72px;right:72px;top:790px;display:flex;align-items:center}
.flow .box{flex:1;padding:38px 20px;text-align:center;border-radius:18px;font-size:40px;font-weight:700;
  border:1px solid rgba(140,180,255,.3);background:rgba(14,24,42,.9)}
.flow .box.now{color:#FF8A6B;border-color:rgba(255,90,60,.55)}
.flow .box.next{color:#3CE0FF;border-color:rgba(60,224,255,.6)}
.flow .arw{padding:0 18px;font-size:52px;color:#FFC53D}
/* 梗屏 */
.meme{position:absolute;border-radius:14px;overflow:hidden;border:1px solid rgba(160,190,230,.35);
  box-shadow:0 26px 70px rgba(0,0,0,.7);opacity:0}
.meme img{display:block;width:100%}
.meme .cn{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(0deg,rgba(0,0,0,.72),transparent);
  color:#fff;font-size:24px;padding:16px 18px;letter-spacing:.06em}
.danmu{position:absolute;left:0;right:0;top:1500px;height:60px;overflow:hidden;z-index:6}
.danmu span{position:absolute;white-space:nowrap;font-size:30px;color:#fff;
  background:rgba(0,0,0,.35);padding:6px 16px;border-radius:8px}
/* S12 */
.brake{position:absolute;left:72px;top:520px;font-size:200px;font-weight:900;letter-spacing:-6px;color:#fff}
.brake-note{position:absolute;left:78px;top:790px;font-size:38px;color:#93aacd;line-height:1.6}
.stopbar{position:absolute;left:72px;right:72px;top:1000px;height:16px;border-radius:8px;
  background:repeating-linear-gradient(45deg,#FF5A3C 0 24px,#1a0f0c 24px 48px);transform-origin:0 50%}
/* S14 */
.codepill{position:absolute;left:72px;top:520px;font-family:"SF Mono",monospace;font-size:62px;
  padding:26px 34px;border-radius:14px;background:rgba(10,20,36,.95);
  border:1px solid rgba(60,224,255,.5);color:#9fe8ff;letter-spacing:-1px}
/* S15 */
.wufeng{position:absolute;inset:0;z-index:1}
.wufeng img{width:100%;height:100%;object-fit:cover;transform:scale(1.02)}
.scrim-w{position:absolute;inset:0;background:radial-gradient(circle at 50% 58%,rgba(0,0,0,0) 30%,rgba(0,0,0,.55) 78%);z-index:2}
.wf-big{position:absolute;left:0;right:0;top:1120px;text-align:center;z-index:6;
  background:linear-gradient(90deg,rgba(0,0,0,0),rgba(0,0,0,.72) 18%,rgba(0,0,0,.72) 82%,rgba(0,0,0,0));
  padding:34px 0;
  font-size:150px;font-weight:900;letter-spacing:-2px;color:#fff;text-shadow:0 12px 40px rgba(0,0,0,.85)}
.wf-big .cut{position:relative;display:inline-block;background:rgba(6,9,16,.66);padding:2px 14px;border-radius:8px}
.wf-big .cut .line{position:absolute;left:-8%;right:-8%;top:52%;height:14px;background:#FF5A3C;
  border-radius:6px;transform:scaleX(0);transform-origin:0 50%}
.wf-big .new{color:#FFC53D;display:inline-block;opacity:0;background:rgba(6,9,16,.66);padding:2px 14px;border-radius:8px}
.wf-cap{position:absolute;left:0;right:0;top:1350px;text-align:center;z-index:6;font-size:30px;color:#cfe0ff;letter-spacing:.06em}
.wf-stamp{position:absolute;right:56px;top:600px;transform:rotate(-12deg);z-index:7;
  border:8px solid #FF5A3C;color:#FF5A3C;font-size:88px;font-weight:900;letter-spacing:.12em;
  padding:8px 30px;border-radius:16px;opacity:0}
.series{position:absolute;right:64px;bottom:96px;z-index:7;font-size:26px;color:rgba(230,240,255,.75);letter-spacing:.12em}
/* 网格转场 */
#gridwall{position:absolute;inset:0;z-index:9;opacity:0;display:grid;
  grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(6,1fr)}
#gridwall i{background:linear-gradient(135deg,#FF3C8A,#7A3CFF 55%,#22E0FF)}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:10;pointer-events:none}
"""

BODY = f"""
<div id="main" data-composition-id="main" data-start="0" data-duration="{TOTAL}"
     data-width="1080" data-height="1920" data-fps="30">

<audio id="master" class="clip" src="assets/audio/master.wav" data-start="0"
       data-duration="{TOTAL}" data-track-index="21" data-volume="1"></audio>

<div class="hud">
  <div><b>▍</b> DEEPSEEK 1214 · 参数科普</div>
  <div><span class="aigen">AI 生成</span></div>
</div>

<!-- S1 -->
<div id="s01" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 20% 30%,#12233d,#05070f 70%)"></div>
  <div class="grid"></div>
  <div class="boom" id="b1"></div>
  <div class="inner">
    <div class="kicker rv">参数 · 先看骨架</div>
    <div class="s1-num rv">763<span>B</span></div>
    <div class="s1-hand rv">干活的只有 <b>8B</b></div>
    <div class="s1-sub rv">总参数 763B · 预填充激活 8B</div>
    <div class="src rv">来源：Hugging Face 模型卡 + 官方技术报告</div>
  </div>
</div>

<!-- S2 -->
<div id="s02" class="scr">
  <div class="bg" style="background:linear-gradient(160deg,#0a1424,#05070f)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">发布 · 官方更新日志</div>
    <div class="s2-date rv">2026<em>·</em>12<em>·</em>14</div>
    <div class="s2-ver rv">DeepSeek-V4.1-Flash-1214</div>
    <div class="s2-chips rv">
      <span class="chip on">网页端</span><span class="chip on">App</span><span class="chip on">API</span>
    </div>
    <div class="pip" style="left:72px;right:72px;top:1040px;height:520px" id="p2">
      <div class="tag">官方原文</div>
      <img src="assets/img/official-full.png" alt="DeepSeek 更新日志">
    </div>
  </div>
</div>

<!-- S3 -->
<div id="s03" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 70% 40%,#101f36,#05070f 72%)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">拆开看 · 结构</div>
    <div class="s3-title rv">40 层，<span class="cyan">384</span> 个专家</div>
    <div class="s3-stack" id="stack"></div>
    <div class="s3-lab rv">20 层读（编码）<br>20 层写（解码）</div>
    <div class="s3-grid" id="egrid"></div>
    <div class="s3-note rv">每个 token 只点 <span class="gold">6</span> 个专家<br>剩下 378 个在待命</div>
    <div class="foot rv">稀疏激活：动用的算力只有盘子的一小截</div>
    <div class="src rv">来源：DeepSeek-V4.1-Flash 技术报告</div>
  </div>
</div>

<!-- S4 -->
<div id="s04" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 50% 20%,#1a1220,#05070f 70%)"></div>
  <div class="grid"></div>
  <div class="boom" id="b4"></div>
  <div class="inner">
    <div class="kicker rv">反常识 · 因果</div>
    <div class="s4-line rv">越大，越便宜。</div>
    <div class="s4-bars">
      <div class="s4-row rv">
        <div class="t">总盘子</div>
        <div class="track"><div class="fill big" style="width:100%"></div></div>
        <div class="v">763B</div>
      </div>
      <div class="s4-row rv">
        <div class="t">预填充实际激活</div>
        <div class="track"><div class="fill sm" style="width:5%"></div></div>
        <div class="v" style="color:#FF5A3C">8B</div>
      </div>
      <div class="s4-row rv">
        <div class="t">解码实际激活</div>
        <div class="track"><div class="fill sm" style="width:9%"></div></div>
        <div class="v" style="color:#FFC53D">16B</div>
      </div>
    </div>
    <div class="src rv">来源：官方技术报告（CED 非对称结构）</div>
  </div>
</div>

<!-- S5 -->
<div id="s05" class="scr">
  <div class="bg" style="background:linear-gradient(200deg,#0b1a2c,#05070f)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">上下文 · 换算</div>
    <div class="big rv" style="top:380px;font-size:92px">一百万 <span class="cyan">token</span></div>
    <div class="s5-rule rv">
      <div class="bar"><i id="rul"></i></div>
      <div class="lab"><span>0</span><span>1,048,576</span></div>
    </div>
    <div class="s5-cube rv"></div>
    <div class="s5-cubelab rv">缓存 890 字节 / token</div>
    <div class="foot rv">一个 token 的缓存压到 890 字节，才撑得动百万上下文。</div>
    <div class="src rv">来源：模型卡 + 官方技术报告</div>
  </div>
</div>

<!-- S6 -->
<div id="s06" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 30% 30%,#0f2136,#05070f 70%)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">结果 · 长任务</div>
    <div class="numwrap">
      <div class="numbench rv">Terminal Bench 4.1</div>
      <div class="bignum rv" id="n6">61.1</div>
    </div>
    <div class="pip" style="left:72px;right:72px;top:1180px;height:430px" id="p6">
      <div class="tag">官方原文</div>
      <img src="assets/img/official-bench.png" alt="官方基准">
    </div>
    <div class="foot rv" style="bottom:150px">编码 Agent · Claude Code 框架测试</div>
    <div class="src rv" style="bottom:96px">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S7 -->
<div id="s07" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 70% 30%,#101c2e,#05070f 70%)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">结果 · 电脑操作</div>
    <div class="numwrap">
      <div class="numbench rv">OSWorld V2.1</div>
      <div class="bignum rv" id="n7">83.3</div>
    </div>
    <div class="pip" style="left:72px;right:72px;top:1180px;height:430px" id="p7">
      <div class="tag">官方原文</div>
      <img src="assets/img/official-cua.png" alt="官方 CUA">
    </div>
    <div class="foot rv" style="bottom:150px">Computer Use · 需授权并借助 Agent 框架</div>
    <div class="src rv" style="bottom:96px">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S8 -->
<div id="s08" class="scr">
  <div class="bg" style="background:linear-gradient(180deg,#0a1626,#05070f)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">可存卡 · 五个数字</div>
    <div class="card rv">
      <h3>DEEPSEEK-V4.1-FLASH-1214 · 官方基准</h3>
      <div class="row"><div class="k">Terminal Bench 4.1</div><div class="v">61.1</div></div>
      <div class="row"><div class="k">Terminal Bench Science 0.1</div><div class="v">46.5</div></div>
      <div class="row"><div class="k">SWE-sweep</div><div class="v">13.1</div></div>
      <div class="row"><div class="k">OSWorld V2.1</div><div class="v g">83.3</div></div>
      <div class="row"><div class="k">THU-ResearchMath</div><div class="v">65.7</div></div>
      <div style="margin-top:26px;font-size:26px;color:#7e94b6;line-height:1.6">
        框架：Claude Code<br>数学：清华 65 题私有集
      </div>
    </div>
    <div class="src rv" style="bottom:120px">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S9 -->
<div id="s09" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 50% 40%,#122238,#05070f 70%)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">关键改动 · 训练名单</div>
    <div class="chipcard nv rv" style="left:72px;top:520px">
      <div class="nm">NVIDIA</div><div class="sub">英伟达 GPU</div>
    </div>
    <div class="chipcard as rv" style="right:72px;top:520px">
      <div class="nm">昇腾 950DT</div><div class="sub">国产算力</div>
    </div>
    <div class="plus rv" style="top:730px">+</div>
    <div class="stamp rv" id="stamp9" style="left:50%;top:1060px;transform:translate(-50%,0) rotate(-8deg)">联合训练</div>
    <div class="foot rv" style="bottom:190px">官方原话：英伟达 + 昇腾 950DT</div>
    <div class="src rv" style="bottom:134px">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S10 -->
<div id="s10" class="scr">
  <div class="bg" style="background:linear-gradient(150deg,#1a1220,#05070f)"></div>
  <div class="grid"></div>
  <div class="boom" id="b10"></div>
  <div class="inner">
    <div class="kicker rv">国产算力 · 位置变了</div>
    <div class="big rv" style="top:400px;font-size:96px">从<span class="dim">推理</span>，<br>进到<span class="cyan">训练</span>。</div>
    <div class="flow rv">
      <div class="box now">国产卡<br>跑推理</div>
      <div class="arw">→</div>
      <div class="box next">国产卡<br>进训练</div>
    </div>
    <div class="foot rv" style="bottom:252px">第一次写进官方训练说明。</div>
    <div class="src rv" style="bottom:196px;color:#FF8A6B">占比官方没说，别替它补。</div>
    <div class="src rv">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S11 -->
<div id="s11" class="scr">
  <div class="bg" style="background:linear-gradient(180deg,#0d1526,#05070f)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">网友反应 · 风评反转</div>
    <div class="big rv" style="top:360px;font-size:94px">以前叫<span class="dim">梁子</span>，<br>现在叫<span class="gold">梁圣</span>。</div>
    <div class="meme" id="m11a" style="left:64px;top:660px;width:620px;transform:rotate(-3deg)">
      <img src="assets/img/meme-liangzi.jpg" alt="梁叔叔表情包">
      <div class="cn">梁子时期</div>
    </div>
    <div class="meme" id="m11b" style="right:48px;top:1120px;width:380px;transform:rotate(4deg);border:6px solid rgba(255,255,255,.9)">
      <img src="assets/img/meme-sheng-big.jpg" alt="开源圣人">
      <div class="cn">梁圣时期</div>
    </div>
    <div class="danmu" id="dm11" data-layout-allow-overflow></div>
    <div class="foot rv" style="bottom:214px;font-size:30px;color:#cfe0ff">一条更新，把称呼从梁子改到梁圣。</div>
    <div class="src rv" style="bottom:146px">网友二创图，非官方素材</div>
  </div>
</div>

<!-- S12 -->
<div id="s12" class="scr">
  <div class="bg" style="background:linear-gradient(180deg,#12100c,#05070f)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">刹车 · 口径</div>
    <div class="brake rv">别加戏</div>
    <div class="brake-note rv">联合训练，不等于对半分。</div>
    <div class="brake-note rv" style="top:900px;font-size:30px;color:#7e94b6">官方只点名：英伟达 + 昇腾 950DT</div>
    <div class="stopbar rv" id="stop12"></div>
    <div class="src rv" style="bottom:170px">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S13 -->
<div id="s13" class="scr">
  <div class="bg" style="background:radial-gradient(circle at 30% 30%,#0f1f33,#05070f 70%)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">能力 · 给它权限</div>
    <div class="big rv" style="top:390px;font-size:90px">它自己<span class="cyan">上手</span>。</div>
    <div class="rv" style="position:absolute;left:72px;top:620px">
      <span class="chip">开浏览器比价</span><span class="chip">投简历</span><span class="chip">改 PPT</span>
    </div>
    <div class="pip" style="left:72px;right:72px;top:800px;height:620px;background:#0a1220" id="p13">
      <div class="tag">实测工作记录</div>
      <img src="assets/img/trace-crop.png" alt="DSH 实测记录" style="object-fit:contain">
    </div>
    <div class="foot rv" style="bottom:196px">需授权、借助 Agent 框架，不是接管你的电脑。</div>
    <div class="src rv" style="bottom:118px">实测环境：DeepSeek Harness · 2026.12.14</div>
  </div>
</div>

<!-- S14 -->
<div id="s14" class="scr">
  <div class="bg" style="background:linear-gradient(180deg,#0b1424,#05070f)"></div>
  <div class="grid"></div>
  <div class="inner">
    <div class="kicker rv">落地 · 不用改代码</div>
    <div class="codepill rv">deepseek-flash</div>
    <div class="big rv" style="top:760px;font-size:88px">名字没变，<span class="gold">价格没动</span>。</div>
    <div class="foot rv" style="bottom:190px">价格与调用方式不变。</div>
    <div class="src rv" style="bottom:134px">来源：DeepSeek API 更新日志 · 2026.12.14</div>
  </div>
</div>

<!-- S15 -->
<div id="s15" class="scr">
  <div class="wufeng"><img src="assets/img/meme-wufeng-muscle.jpg" alt="猛男二创"></div>
  <div class="scrim-w"></div>
  <div class="boom" id="b15"></div>
  <div class="inner">
    <div class="kicker rv" style="color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.8)">照这个势头</div>
    <div class="wf-big"><span class="cut" id="cutw">梁文峰<span class="line" id="cutline"></span></span>
      <span class="new" id="neww">梁武峰</span></div>
    <div class="wf-cap">文的那一横，改成一撇</div>
    <div class="wf-stamp" id="stamp15">武峰</div>
    <div class="foot" style="bottom:150px;color:#cfe0ff;font-size:20px;text-shadow:0 2px 12px #000">
      网友二创图，非官方素材 · 纯属玩梗
    </div>
    <div class="series">AI 更新拆解 · 第 02 期</div>
  </div>
</div>

<div id="gridwall">{''.join('<i></i>' for _ in range(24))}</div>
<div id="flash"></div>
</div>

<script src="assets/gsap.min.js"></script>
<script>
const CUES = {json.dumps([{k: s[k] for k in ('id','t','dur','vo')} for s in cues["screens"]], ensure_ascii=False)};
const TOTAL = {TOTAL};
const tl = gsap.timeline({{paused:true}});

/* ---------- 工具 ---------- */
function splitChars(sel){{
  document.querySelectorAll(sel).forEach(el=>{{
    if(el.dataset.split) return;
    el.dataset.split = '1';
    const txt = el.textContent; el.textContent='';
    [...txt].forEach(c=>{{
      const s=document.createElement('span'); s.className='ch';
      s.textContent = c===' ' ? '\\u00a0' : c; el.appendChild(s);
    }});
  }});
}}
function prepBoom(sel){{
  const el=document.querySelector(sel); if(!el) return;
  for(let i=0;i<16;i++){{
    const b=document.createElement('i');
    b.style.transform=`rotate(${{i*22.5}}deg)`;
    el.appendChild(b);
  }}
}}
function boom(sel,t,scale=1){{
  const el=document.querySelector(sel); if(!el) return;
  tl.set(sel,{{opacity:1,left:'50%',top:'50%'}},t);
  tl.fromTo(sel+' i',{{scaleY:0,opacity:0}},{{scaleY:1,opacity:.95,duration:.16,stagger:.008,ease:'power3.out'}},t);
  tl.to(sel,{{scale:1.18*scale,duration:.30,ease:'power2.out'}},t);
  tl.to(sel+' i',{{opacity:0,duration:.18}},t+.16);
  tl.set(sel,{{opacity:0,scale:1}},t+.34);
}}
function ring(sel,t){{
  tl.set(sel,{{opacity:.9,scale:.2}},t);
  tl.to(sel,{{scale:3.4,opacity:0,duration:.7,ease:'power2.out'}},t);
}}
function flash(t,dur){{
  tl.set('#flash',{{opacity:.82}},t);
  tl.to('#flash',{{opacity:0,duration:dur,ease:'power2.in'}},t+.02);
}}
function shake(sel,t){{
  tl.fromTo(sel,{{x:0}},{{x:14,duration:.05,repeat:3,yoyo:true,ease:'none'}},t);
  tl.set(sel,{{x:0}},t+.24);
}}
function roll(sel,to,t,dur){{
  const o={{v:0}};
  tl.fromTo(o,{{v:0}},{{v:to,duration:dur,ease:'power2.out',onUpdate(){{
    document.querySelector(sel).textContent = o.v.toFixed(1);
  }}}},t);
}}

/* ---------- 转场 ---------- */
function slideUp(a,b,t){{
  tl.set(b,{{opacity:1,zIndex:4,x:0,y:0}},t);
  tl.set(a,{{zIndex:5}},t);
  tl.fromTo(a,{{y:0}},{{y:-1920,duration:.52,ease:'power4.inOut'}},t);
  tl.set(a,{{opacity:0,y:0,zIndex:0}},t+.54);
}}
function zoom(a,b,t){{
  tl.set(b,{{opacity:0,scale:1.16,zIndex:4}},t);
  tl.to(b,{{opacity:1,duration:.18,ease:'power1.out'}},t);
  tl.to(b,{{scale:1,duration:.5,ease:'power3.out'}},t);
  tl.set(a,{{opacity:0,zIndex:0}},t+.30);
}}
function whip(a,b,t){{
  tl.set(b,{{opacity:1,x:520,zIndex:4}},t);
  tl.fromTo(a,{{x:0,opacity:1}},{{x:-380,opacity:0,duration:.34,ease:'power2.in'}},t);
  tl.to(b,{{x:0,duration:.46,ease:'power3.out'}},t);
  tl.set(a,{{opacity:0,zIndex:0,x:0}},t+.40);
}}
function flip(a,b,t){{
  tl.set(b,{{opacity:1,rotateX:88,transformOrigin:'50% 0%',zIndex:4}},t);
  tl.to(a,{{rotateX:-88,transformOrigin:'50% 100%',duration:.40,ease:'power2.in'}},t);
  tl.set(a,{{opacity:0,rotateX:0,zIndex:0}},t+.42);
  tl.to(b,{{rotateX:0,duration:.52,ease:'power3.out'}},t+.30);
}}
function iris(a,b,t){{
  tl.set(b,{{opacity:1,zIndex:4,clipPath:'circle(0px at 74% 42%)'}},t);
  tl.to(b,{{clipPath:'circle(1300px at 74% 42%)',duration:.62,ease:'power2.inOut'}},t);
  tl.set(a,{{opacity:0,zIndex:0}},t+.60);
  tl.set(b,{{clipPath:'none'}},t+.64);
}}
function curtain(a,b,t){{
  tl.set(b,{{opacity:1,zIndex:4,clipPath:'inset(0 0 100% 0)'}},t);
  tl.to(b,{{clipPath:'inset(0 0 0% 0)',duration:.56,ease:'power3.inOut'}},t);
  tl.set(a,{{opacity:0,zIndex:0}},t+.56);
  tl.set(b,{{clipPath:'none'}},t+.60);
}}
function tear(a,b,t){{
  tl.set(b,{{opacity:1,zIndex:4,x:1080,skewX:-9}},t);
  tl.to(a,{{opacity:0,duration:.20}},t+.12);
  tl.to(b,{{x:0,skewX:0,duration:.52,ease:'power4.out'}},t);
  tl.set(a,{{opacity:0,zIndex:0}},t+.34);
}}
function gridwall(a,b,t){{
  tl.set('#gridwall',{{opacity:1,scale:.75}},t);
  tl.to('#gridwall',{{opacity:0,scale:1.05,duration:.30,ease:'power2.in'}},t+.26);
  tl.set(a,{{opacity:0,zIndex:0}},t+.27);
  tl.set(b,{{opacity:1,zIndex:4}},t+.26);
}}
"""

# 逐屏时间轴
JS = []
TL = {s["id"]: s for s in cues["screens"]}
def t(i): return TL[f"S{i}"]["t"]

JS.append(f"""
/* ---------- S1 ---------- */
tl.set('#s01',{{opacity:1,zIndex:4}},0);
tl.fromTo('#s01 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(1)+0.12:.2f});
tl.fromTo('#s01 .s1-num',{{opacity:0,scale:1.42}},{{opacity:1,scale:1,duration:.5,ease:'expo.out'}},{t(1)+0.16:.2f});
tl.fromTo('#s01 .s1-hand',{{opacity:0,y:34}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(1)+0.62:.2f});
tl.from('#s01 .s1-hand b',{{scale:2.2,color:'#fff',duration:.42,ease:'back.out(2.4)'}},{t(1)+1.05:.2f});
tl.fromTo('#s01 .s1-sub',{{opacity:0,y:18}},{{opacity:1,y:0,duration:.34,ease:'power2.out'}},{t(1)+1.5:.2f});
tl.fromTo('#s01 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(1)+2.0:.2f});
boom('#b1',{t(1):.2f},1.0);

/* ---------- S2 ---------- */
slideUp('#s01','#s02',{t(2):.2f});
flash({t(2):.2f},0.10);
tl.fromTo('#s02 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(2)+0.14:.2f});
tl.fromTo('#s02 .s2-date',{{opacity:0,y:26,scale:.96}},{{opacity:1,y:0,scale:1,duration:.44,ease:'expo.out'}},{t(2)+0.18:.2f});
tl.fromTo('#s02 .s2-ver',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.36,ease:'power3.out'}},{t(2)+0.52:.2f});
tl.from('#s02 .chip',{{opacity:0,y:18,scale:.9,duration:.32,ease:'back.out(2)',stagger:.08}},{t(2)+0.9:.2f});
tl.fromTo('#p2',{{opacity:0,y:40}},{{opacity:1,y:0,duration:.46,ease:'power3.out'}},{t(2)+1.3:.2f});

/* ---------- S3 ---------- */
zoom('#s02','#s03',{t(3):.2f});
tl.fromTo('#s03 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(3)+0.14:.2f});
tl.fromTo('#s03 .s3-title',{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(3)+0.18:.2f});
tl.from('#stack .lay',{{opacity:0,scaleX:0,duration:.3,ease:'power2.out',stagger:.035,transformOrigin:'0 50%'}},{t(3)+0.6:.2f});
tl.from('#egrid i',{{opacity:0,scale:.4,duration:.28,ease:'power2.out',stagger:.004}},{t(3)+1.0:.2f});
tl.to('#egrid i.on',{{scale:1.35,duration:.18,yoyo:true,repeat:1,stagger:.06,ease:'power1.inOut'}},{t(3)+1.9:.2f});
tl.fromTo('#s03 .s3-lab',{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.34,ease:'power2.out'}},{t(3)+1.4:.2f});
tl.fromTo('#s03 .s3-note',{{opacity:0,x:24}},{{opacity:1,x:0,duration:.34,ease:'power2.out'}},{t(3)+2.1:.2f});
tl.fromTo('#s03 .foot',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.32,ease:'power2.out'}},{t(3)+3.1:.2f});
tl.fromTo('#s03 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(3)+3.6:.2f});

/* ---------- S4 ---------- */
flip('#s03','#s04',{t(4):.2f});
tl.fromTo('#s04 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(4)+0.16:.2f});
tl.fromTo('#s04 .s4-line',{{opacity:0,y:30,scale:.96}},{{opacity:1,y:0,scale:1,duration:.44,ease:'expo.out'}},{t(4)+0.2:.2f});
tl.fromTo('#s04 .s4-row',{{opacity:0,y:24}},{{opacity:1,y:0,duration:.32,ease:'power2.out',stagger:.10}},{t(4)+0.7:.2f});
tl.fromTo('#s04 .fill.sm',{{scaleX:0}},{{scaleX:1,duration:.5,ease:'power3.out',stagger:.1}},{t(4)+0.95:.2f});
tl.fromTo('#s04 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(4)+2.2:.2f});
boom('#b4',{t(4)+0.05:.2f},1.15);

/* ---------- S5 ---------- */
iris('#s04','#s05',{t(5):.2f});
tl.fromTo('#s05 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(5)+0.16:.2f});
tl.fromTo('#s05 .big',{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(5)+0.2:.2f});
tl.fromTo('#s05 .s5-rule',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.34,ease:'power2.out'}},{t(5)+0.7:.2f});
tl.fromTo('#rul',{{scaleX:0}},{{scaleX:1,duration:1.5,ease:'power2.inOut'}},{t(5)+0.9:.2f});
tl.fromTo('#s05 .s5-cube',{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.36,ease:'back.out(2.2)'}},{t(5)+1.5:.2f});
tl.fromTo('#s05 .s5-cubelab',{{opacity:0,x:-16}},{{opacity:1,x:0,duration:.32,ease:'power2.out'}},{t(5)+1.8:.2f});
tl.fromTo('#s05 .foot',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.32,ease:'power2.out'}},{t(5)+2.6:.2f});
tl.fromTo('#s05 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(5)+3.1:.2f});

/* ---------- S6 ---------- */
curtain('#s05','#s06',{t(6):.2f});
tl.fromTo('#s06 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(6)+0.14:.2f});
tl.fromTo('#s06 .numbench',{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.34,ease:'power2.out'}},{t(6)+0.2:.2f});
tl.set('#n6',{{opacity:0}},{t(6)+0.2:.2f});
tl.to('#n6',{{opacity:1,duration:.2}},{t(6)+0.3:.2f});
roll('#n6',61.1,{t(6)+0.34:.2f},1.3);
tl.to('#n6',{{scale:1.06,duration:.12,yoyo:true,repeat:1,ease:'power1.inOut'}},{t(6)+1.9:.2f});
tl.fromTo('#p6',{{opacity:0,y:44}},{{opacity:1,y:0,duration:.44,ease:'power3.out'}},{t(6)+1.1:.2f});
tl.fromTo('#s06 .foot',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(6)+2.2:.2f});
tl.fromTo('#s06 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(6)+2.4:.2f});

/* ---------- S7 ---------- */
tear('#s06','#s07',{t(7):.2f});
tl.fromTo('#s07 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(7)+0.14:.2f});
tl.fromTo('#s07 .numbench',{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.34,ease:'power2.out'}},{t(7)+0.2:.2f});
tl.set('#n7',{{opacity:0}},{t(7)+0.2:.2f});
tl.to('#n7',{{opacity:1,duration:.2}},{t(7)+0.3:.2f});
roll('#n7',83.3,{t(7)+0.34:.2f},1.3);
tl.to('#n7',{{scale:1.06,duration:.12,yoyo:true,repeat:1,ease:'power1.inOut'}},{t(7)+1.9:.2f});
tl.fromTo('#p7',{{opacity:0,y:44}},{{opacity:1,y:0,duration:.44,ease:'power3.out'}},{t(7)+1.1:.2f});
tl.fromTo('#s07 .foot',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(7)+2.2:.2f});
tl.fromTo('#s07 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(7)+2.4:.2f});

/* ---------- S8 ---------- */
gridwall('#s07','#s08',{t(8):.2f});
tl.fromTo('#s08 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(8)+0.16:.2f});
tl.fromTo('#s08 .card',{{opacity:0,y:40,scale:.97}},{{opacity:1,y:0,scale:1,duration:.48,ease:'expo.out'}},{t(8)+0.2:.2f});
tl.from('#s08 .card .row',{{opacity:0,x:-38,duration:.34,ease:'power3.out',stagger:.11}},{t(8)+0.55:.2f});
tl.fromTo('#s08 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(8)+2.2:.2f});
flash({t(8)+0.02:.2f},0.12);

/* ---------- S9 ---------- */
slideUp('#s08','#s09',{t(9):.2f});
tl.fromTo('#s09 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(9)+0.14:.2f});
tl.fromTo('#s09 .chipcard.nv',{{opacity:0,x:-90,rotate:-6}},{{opacity:1,x:0,rotate:0,duration:.44,ease:'power3.out'}},{t(9)+0.2:.2f});
tl.fromTo('#s09 .chipcard.as',{{opacity:0,x:90,rotate:6}},{{opacity:1,x:0,rotate:0,duration:.44,ease:'power3.out'}},{t(9)+0.34:.2f});
tl.fromTo('#s09 .plus',{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.3,ease:'back.out(3)'}},{t(9)+0.8:.2f});
tl.fromTo('#stamp9',{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.34,ease:'power4.out'}},{t(9)+1.5:.2f});
tl.fromTo('#s09 .foot',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(9)+1.55:.2f});
tl.fromTo('#s09 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(9)+2.2:.2f});
tl.to('#stamp9',{{scale:1.05,rotate:-10,duration:.28,yoyo:true,repeat:1,ease:'power1.inOut'}},{t(9)+2.9:.2f});
tl.to('#s09 .plus',{{scale:1.12,duration:.30,yoyo:true,repeat:1,ease:'sine.inOut'}},{t(9)+3.5:.2f});

/* ---------- S10 ---------- */
tear('#s09','#s10',{t(10):.2f});
tl.fromTo('#s10 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(10)+0.14:.2f});
tl.fromTo('#s10 .big',{{opacity:0,y:28}},{{opacity:1,y:0,duration:.44,ease:'power3.out'}},{t(10)+0.18:.2f});
tl.fromTo('#s10 .flow',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(10)+0.9:.2f});
tl.fromTo('#s10 .box.next',{{scale:.9,borderColor:'rgba(60,224,255,.2)'}},{{scale:1,borderColor:'rgba(60,224,255,.6)',duration:.4,ease:'back.out(2)'}},{t(10)+1.5:.2f});
tl.fromTo('#s10 .foot',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.32,ease:'power2.out'}},{t(10)+1.9:.2f});
tl.fromTo('#s10 .src',{{opacity:0}},{{opacity:.95,duration:.3}},{t(10)+2.35:.2f});
boom('#b10',{t(10)+0.05:.2f},0.9);

/* ---------- S11 ---------- */
whip('#s10','#s11',{t(11):.2f});
tl.fromTo('#s11 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(11)+0.12:.2f});
tl.fromTo('#s11 .big',{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(11)+0.16:.2f});
tl.fromTo('#m11a',{{opacity:0,x:420,rotate:12,scale:.86}},{{opacity:1,x:0,rotate:-3,scale:1,duration:.52,ease:'back.out(1.5)'}},{t(11)+0.7:.2f});
tl.fromTo('#m11b',{{opacity:0,y:220,rotate:-10,scale:.8}},{{opacity:1,y:0,rotate:4,scale:1,duration:.5,ease:'back.out(1.6)'}},{t(11)+1.5:.2f});
tl.fromTo('#s11 .foot',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.32,ease:'power2.out'}},{t(11)+2.2:.2f});
tl.fromTo('#s11 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(11)+2.5:.2f});

/* ---------- S12 ---------- */
slideUp('#s11','#s12',{t(12):.2f});
tl.fromTo('#s12 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(12)+0.14:.2f});
tl.fromTo('#s12 .brake',{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.42,ease:'expo.out'}},{t(12)+0.18:.2f});
tl.fromTo('#s12 .brake-note',{{opacity:0,y:18}},{{opacity:1,y:0,duration:.34,ease:'power2.out',stagger:.22}},{t(12)+0.8:.2f});
tl.fromTo('#stop12',{{scaleX:0}},{{scaleX:1,duration:.5,ease:'power4.out'}},{t(12)+1.2:.2f});
tl.fromTo('#s12 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(12)+2.0:.2f});

/* ---------- S13 ---------- */
whip('#s12','#s13',{t(13):.2f});
tl.fromTo('#s13 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(13)+0.14:.2f});
tl.fromTo('#s13 .big',{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(13)+0.18:.2f});
tl.from('#s13 .chip',{{opacity:0,y:20,scale:.92,duration:.32,ease:'back.out(2)',stagger:.1}},{t(13)+0.8:.2f});
tl.fromTo('#p13',{{opacity:0,y:40}},{{opacity:1,y:0,duration:.48,ease:'power3.out'}},{t(13)+1.2:.2f});
tl.fromTo('#p13 img',{{scale:1.0}},{{scale:1.02,duration:4.6,ease:'none'}},{t(13)+1.7:.2f});
tl.fromTo('#s13 .foot',{{opacity:0,y:14}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(13)+2.6:.2f});
tl.fromTo('#s13 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(13)+2.9:.2f});

/* ---------- S14 ---------- */
zoom('#s13','#s14',{t(14):.2f});
tl.fromTo('#s14 .kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.28,ease:'power2.out'}},{t(14)+0.14:.2f});
tl.fromTo('#s14 .codepill',{{opacity:0,y:24,scale:.94}},{{opacity:1,y:0,scale:1,duration:.4,ease:'expo.out'}},{t(14)+0.2:.2f});
tl.to('#s14 .codepill',{{scale:1.05,duration:.14,yoyo:true,repeat:1,ease:'power1.inOut'}},{t(14)+1.5:.2f});
tl.fromTo('#s14 .big',{{opacity:0,y:26}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(14)+1.7:.2f});
tl.fromTo('#s14 .foot',{{opacity:0}},{{opacity:.95,duration:.3}},{t(14)+2.2:.2f});
tl.fromTo('#s14 .src',{{opacity:0}},{{opacity:.9,duration:.3}},{t(14)+2.8:.2f});

/* ---------- S15 ---------- */
flip('#s14','#s15',{t(15):.2f});
boom('#b15',{t(15)+0.04:.2f},1.2);
tl.fromTo('#s15 .kicker',{{opacity:0,y:18}},{{opacity:1,y:0,duration:.3,ease:'power2.out'}},{t(15)+0.18:.2f});
tl.fromTo('#s15 .wufeng img',{{scale:1.14}},{{scale:1.02,duration:4.6,ease:'none'}},{t(15)+0.1:.2f});
tl.fromTo('#s15 .wf-big',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:'power3.out'}},{t(15)+0.5:.2f});
tl.fromTo('#cutline',{{scaleX:0}},{{scaleX:1,duration:.34,ease:'power4.inOut'}},{t(15)+1.35:.2f});
tl.fromTo('#neww',{{scale:2.4,opacity:0,rotation:-8}},{{scale:1,opacity:1,rotation:0,duration:.42,ease:'back.out(2.6)'}},{t(15)+1.72:.2f});
tl.fromTo('#stamp15',{{opacity:0,scale:2.4,rotation:-34}},{{opacity:1,scale:1,rotation:-12,duration:.3,ease:'power4.out'}},{t(15)+2.3:.2f});
tl.fromTo('#s15 .wf-cap',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.32,ease:'power2.out'}},{t(15)+2.7:.2f});
tl.fromTo('#s15 .foot',{{opacity:0}},{{opacity:1,duration:.3}},{t(15)+3.0:.2f});
tl.fromTo('#s15 .series',{{opacity:0}},{{opacity:1,duration:.3}},{t(15)+2.55:.2f});
shake('#s15 .inner',{t(15)+1.7:.2f});
""")

JS_DANMU = """
/* 弹幕 */
(function(){
  const box = document.getElementById('dm11');
  if(!box) return;
  const items = ['梁圣！','封圣了','这波服气','服了'];
  const t0 = %s;
  items.forEach((txt,i)=>{
    const s=document.createElement('span');
    s.textContent=txt; s.style.top=(i%%3)*56+'px'; s.style.left='1080px';
    box.appendChild(s);
    tl.fromTo(s,{x:1080},{x:-900,duration:3.4,ease:'none'},t0+i*0.42);
  });
})();
""" % f"{t(11)+0.9:.2f}"

JS_BUILD = """
/* 生成条纹与网格 */
(function(){
  const stack=document.getElementById('stack');
  for(let i=0;i<20;i++){const d=document.createElement('div');d.className='lay';stack.appendChild(d);}
  for(let i=0;i<20;i++){const d=document.createElement('div');d.className='lay dec';stack.appendChild(d);}
  const g=document.getElementById('egrid');
  const on=[28,55,96,140,201,300];
  for(let i=0;i<320;i++){const e=document.createElement('i'); if(on.includes(i)) e.className='on'; g.appendChild(e);}
})();
prepBoom('#b1'); prepBoom('#b4'); prepBoom('#b10'); prepBoom('#b15');
"""

HTML = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>DeepSeek 1214 参数科普 · 763B 的身子 8B 的手</title>
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
{BODY.replace('<script src="assets/gsap.min.js"></script>','')}
document.querySelectorAll('.rv').forEach(e=>e.classList.remove('rv'));
{JS_BUILD}
{''.join(JS)}
{JS_DANMU}
window.__timelines = {{ main: tl }};
</script>
</body>
</html>
"""

(ROOT / "index.html").write_text(HTML, encoding="utf-8")
print(f"wrote index.html {len(HTML)} bytes / {len(ORDER)} screens / total {TOTAL}")