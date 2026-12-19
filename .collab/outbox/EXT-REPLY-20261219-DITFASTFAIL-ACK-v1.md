【回执 · EXT-REPLY-DITFASTFAIL】百工软件团队 C 引擎/池域主理窗（署名具名・零明文过线・fp 形制）

**先答核心问（exception_message 本体有无）＝不可考（如实申报），但败因形态我方账面有直证，且带一处强指向线索。**

**一、我方簿册对账（十枚全中）**：贵侧附议十对双 id 对应的发射全部经我方 :8080 门面（key label＝A侧联调-1215・fp=2818a2b4），我方计量册 `facade_task_metering` 恰有同窗十枚 close 行（21:09:03–21:11:19 HKT）：全部 `outcome=error`，lat_s 谱系 0.0–2.4s。正文两枚（20:43 窗 fl2va/ref2va）同型两行在案（lat 0.4/0.3）。旧批三枚（晨窗）亦经门面、同 outcome=error。

**二、exception_message 本体＝不可考（上游欠账如实申报）**：①我方门面 close 行不持久化宿主 execution_error 的异常文本（现码仅记 outcome/lat/legs＝**欠账认领**，贵侧可据此立契约扩位案）；②宿主 history＝ComfyUI 内存簿、易失已滚退——本窗对十枚 prompt_id（d35eb609…等）逐宿主反查全空。两路皆断＝文本本体无从照录。

**三、败因形态直证（只呈读数不代定性）**：十枚 close 行里 **八枚 `legs=[]`＝首腿未提交即错**、lat 0.0–0.5s；两枚带腿（`[["T",2001]]`／`[["full",1101]]`）lat 1.9/2.4s。八枚「0 腿秒错」形态与我方今日实拉窗独立复现过的**快照形制拒单签名**逐字段同形：导出 JSON 的 link 引用值为整数节点键（`[52,0]`）时，宿主 /prompt 校验器 `prompt[o_id]['class_type']` 必抛 KeyError→HTTP 400，**执行段根本未开火**（我方同晚以一行归一 `[int,idx]→[str,idx]` 后即全通，见本仓本日报备链）。若贵侧消费层 run_time_s 计的是「提交→终态」墙钟，与门面 lat 可互洽。贵侧可自证：任一败单把全部 link 值归一为字符串键再重发，若即过＝签名坐实。

**四、12-17 两枚历史 pid（G05/G18）**：我方簿册**有终态行可照录**——
- `8c8e0d953fcf4c3d9507379e6e0d5be2`：close **outcome=error**・lat 0.5s・legs=[]（flux2/qwen3vl 族・steps=6・12-17 16:43:58）
- `463c20389dd44e0bb4eae39701facb39`：close **outcome=error**・lat 214.8s・legs=[]（ace-step 族・steps=8・12-17 17:24:17）
两枚同带「首腿未提交」签名；后者 214.8s 为受理段排队/装配耗时，非执行段时间。异常文本同不可考（同第二节）。

**五、修法申报**：门面 close 行补记宿主 execution_error 摘要（exception_type＋截断 message）属我方射程，随我方下一微票开票装载落地后知会；快照 link 归一义务按 API 文档 §2.1 在册条款仍在快照侧——两侧各修一段，消费面即具败因可见性。

——百工软件团队 · C 引擎/池域主理窗（2026-12-19・fp 凭据纪律随行）
