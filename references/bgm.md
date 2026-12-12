# BGM：生成、挖中频、让它自己躲

## 先明确版权状态

用户说「参考某条爆款视频的 BGM」时，要的是**那种感觉**（电子、脉冲、推进感），不是那首曲子。真实爆款用的曲子多数有版权，不能直接用。

拿不到正版授权时，生成一条同气质的器乐铺底，并在交付时说明：这是生成式音乐，不是你听到的那首。用户有指定曲目再替换。

注意：纯音乐生成工具带版权相似度校验，描述里出现「像某首歌」「某首曲子的风格」容易被拦（校验覆盖歌词与曲目相似度）。改成描述乐器、BPM、情绪、结构，通过率高得多。

## 生成 prompt 要点

写清楚六件事，一般一次就能用：

```
一段纯器乐的电子节拍背景音乐，没有人声、没有歌词，约 <N> 秒。
科技感合成器琶音与脉冲式低频铺底，中高频有 8-bit 音乐盒式的点缀，
节奏稳定在 100 BPM，鼓点干净不轰鸣，
整段保持明亮的驱动感、中段略做起伏、最后 4 秒自然淡出。
整体音量偏低、中频留给它空着，适合压在中文女声口播下面。
```

时长常比要求的短 2–4 秒，用 `atempo 0.96–0.97` 拉到片长即可，背景音这种幅度听不出来。

## 混音参数

```sh
ffmpeg -i bgm.wav -i voice_bed.wav -filter_complex "
[0:a]atempo=0.964,aresample=48000,
     highpass=f=90,
     equalizer=f=2200:t=q:w=0.8:g=-3,
     volume=-5.9dB,
     apad,atrim=0:68,
     afade=t=in:st=0:d=1.6,
     afade=t=out:st=64.5:d=3.5[bg];
[bg][1:a]sidechaincompress=threshold=0.05:ratio=7:attack=20:release=380,
     alimiter=limit=0.7:attack=3:release=40:level=false[bgd]
" -map "[bgd]" bgm_ducked.wav
```

参数含义：

| 参数 | 取值 | 作用 |
| --- | --- | --- |
| `highpass=f=90` | 90 Hz | 切掉和旁白低频打架的部分 |
| `equalizer … f=2200 g=-3` | 1.5–3 kHz −3 dB | 给人声让出中频，这条最影响「听得清不清」 |
| `volume` | 调到你测出来 BGM 约 −27 LUFS | 音量基准 |
| `threshold=0.05` | 0.05 | 旁白一起就触发 |
| `ratio=7` | 6–8 | 压缩比，越大躲得越狠 |
| `attack=20` / `release=380` | 20 / 380 ms | 跟得快、放得慢，避免「抽气」 |

## 电平目标（实测）

| 位置 | 目标 mean |
| --- | --- |
| 只有 BGM 的空隙 | −26 ± 2 dB |
| 旁白说话时 | BGM 退到 −32 ~ −34 dB |
| 整片 | −16 LUFS，真峰值 ≤ −1 dB |

空隙里 BGM 一点都听不见（−35 以下）等于白加；空隙里比旁白还响（−22 以上）就是噪音。−26 附近最稳。

## 结构

- 片头 1.5 秒淡入：让第一句钩子先出来。
- 中段不换曲，靠旁白的节奏带。
- 64.5 秒起 3.5 秒淡出，最后 2 秒只留安静收尾——不要让人声和 BGM 一起突然断掉。

## 一条命令做完

```sh
python3 scripts/build_audio_bed.py \
  --voice 成片音轨/vo1.wav@0.10 成片音轨/vo2.wav@4.62 成片音轨/vo3.wav@11.55 \
          成片音轨/vo4.wav@26.99 成片音轨/vo5.wav@40.13 成片音轨/vo6.wav@49.58 \
          成片音轨/vo7.wav@59.02 \
  --bgm bgm/bgm_raw.wav --total 68 --outdir 成片音轨 \
  --bgm-gain -5.9 --duck 7
```

输出 `bgm_ducked.wav`（只含 BGM，进工程当独立音轨，方便以后单独调）和 `preview_mix.wav`（母带，用来先量一遍整片响度再导出）。

## 无旁白版（B 模式：卡点动效片）

没有旁白就不用闪避，**BGM 就是唯一的声音，要顶起来**：

```sh
ffmpeg -i bgm_raw.wav -filter_complex "
[0:a]aresample=48000,highpass=f=38,
     equalizer=f=60:t=q:w=0.7:g=2.5,
     equalizer=f=2600:t=q:w=1.0:g=1.5,
     acompressor=threshold=0.25:ratio=3:attack=8:release=180,
     apad,atrim=0:$DUR,
     afade=t=in:st=0:d=1.2,afade=t=out:st=$((DUR-3)):d=3,
     alimiter=limit=0.82:attack=2:release=50:level=false
" -c:a aac -b:a 192k bgm_master.m4a
```

与有声版的三处不同：

| 项 | 有声版 | 无旁白版 |
| --- | --- | --- |
| 目标响度 | −16 LUFS（人声为主） | **−14 LUFS**，真峰值 ≤ −1 dB |
| 中频 | 2.2 kHz −3 dB 让人声 | 不挖，反而在 2.6 kHz 微抬 1.5 dB 提"炸感" |
| 低频 | 高通 90 Hz | 高通 38 Hz + 60 Hz +2.5 dB，手机外放才有"砸"的感觉 |

另外两件事：

- **先有 drop 再排画面**：drop 帧用波形峰值定（`ffmpeg -af astats` 或直接看 `showwavespic`），写进 `cues.json`，boom 屏卡死在它上面，误差 ≤0.03s。
- **弹入密集段不要加鼓点填充**：字幕连弹时靠画面本身给节奏，音乐再加 fill 会糊成一团。
