# QA 现网对读验收判词 · TK-UNIGW-SIZEINJ-20261214-1 · G5 格（两式）

- 验收席＝QA 分票席位（qa-sizeinj-g5 新实例·fresh 窗·不采信回执自读数）·当轮现跑·2026-12-15
- 被验格＝票 §验收 G5「现网对读直证（换码窗＝重启后·归节点4 执行）两式」＝票面真源＝插件仓 `C:/Work/Projects/comfy-split-gateway/.collab/tickets/TK-UNIGW-SIZEINJ-20261214-1-size-inject.md`（Status=active·G5 定义 :61·证伪条件 :63 全读）
- 被验载荷笔＝插件仓 commit `71f7231041590de7adeb03be3f841c629b1a6589`（恰三枚＝gateway/comfy_gateway.py +86／plugin_declaration.json 1 行／tests 守卫册 +440＝`git show --stat` 现读✓标题含票号＋Refs 三钉＋批文钉）；运行载体＝主仓转递面 `gateway/plugins/comfy_split/comfy_gateway.py`（8080 进程内·pid 27692 在岗·netstat/curl 只读探活 401/400 现读＝两层闸在岗沿主理在册）
- 现场现势＝8080 门面 LISTENING（带 key POST 空体 400＝受理面活＋不带 key GET /object_info 401＝key 闸在岗·两值当轮现跑）；出图腿 comfy-A vport 1101（up·qwen 三件套实载＝两式出图 success 直证）；8188 独立进程已退役＝生产面 MMD 路由经 8080 直供（沿主理在册·非回归）
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数＋`.scratch/.../g5/` 工件）

## 总结论

**式①（t2i 形态）＝PASS · 式②（edit 形态）＝PASS · G5 格＝绿（两式全过·零红零黄·如实登记项 3 枚见 §登记）**

灰度判据消费位＝票 §灰度判据「G5 两式＋G4 邻面全绿＋G2/G3 exact」之中两式枚＝本件出证。证伪条件对咬＝①「出图仍 1024」未发生（实出 256×256 现读）＝未触发；②「edit 档图字节有任何变」未发生（sha256 恒等逐键 diff 空）＝未触发。

机械锁绿≠验收绿申报＝被验含渲染结果类对象（端到端出图像素）＝验收输入两型成物在册＝①现网取证工件节（g5 全工件集＝提交图 canonical／读回图 canonical／history 原始／/view 产物字节流＋PIL 现读）②人类核验（本席亲读逐值：switch=True／diff 恰一枚／256x256／sha 恒等＝坐实）＝不以守卫册绿凑签（守卫册复跑仅列佐证位）。

## 夹具与对齐（现构直证）

- 夹具现构＝插件仓 pack 模板 `image_qwen_image_2_1.json` 现读（三值缺省现读＝468.switch=false／456=1024×1024／474.resolution=0＝与票 §二 白纸段等值＝模板未被改动旁证）；t2i 式＝去 L1-L6＋去 474.images.* 连线＋456.width/height=256（＝守卫册 `_t2i_variant` 同款＋A 复测同拓扑）；edit 式＝images.image_1=[L1,0] 连线在场＋L1.image=`00e9bd94d05f-0_refimg_0.jpg`（1101 input 实存＝`/object_info` 带 key 现读 LoadImage options 在册✓）
- 节点类名对齐＝`GET /object_info`（带 key）现读＝ComfySwitchNode／EmptyLatentImage／TextEncodeQwenImage21／SaveImageAdvanced／KSampler／UNETLoader／CLIPLoader／VAELoader／VAEDecode／QwenImage21Cache／LoadImage **十一枚全 True**（total 1826 nodes）；权重实名对齐＝UNETLoader 域含 `qwen_image_2.1_int8_convrot.safetensors`／CLIPLoader 域含 `qwen3vl_8b_int8_convrot.safetensors`／VAELoader 域含 `qwen_image_2.1_vae_bf16.safetensors`＝夹具三 loader 面值与 1101 实存逐字对齐（`objinfo_alignment.json` 工件）。
- 提交通道＝`POST http://127.0.0.1:8080/prompt`（Authorization: Bearer＝主仓 `.scratch/A-CGW-KEY-20261215.txt` 现读 53 字符）；读回＝`GET /history/<pid>`＋`GET /queue` 现态；产物＝`GET /view?...`。驱动＝`.scratch/TK-UNIGW-SIZEINJ-20261214-1/g5/g5_driver.py`（stdlib＋PIL 读数腿＝网关运行解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）。

## 式① t2i 形态＝PASS（逐值）

现跑命令面（粘贴自 `driver_stdout.log`＋重解析输出）：

```
[t2i] submit status=200 body={"prompt_id": "df0348ef42bb431c8abd5f1d3e9969a7", "node_id": "df0348ef42bb431c8abd5f1d3e9969a7"}
t2i byte_equal= False switch= True diff= [('468.switch', 'false', 'true')]
  sha_before= 323ece046268836568123483b4c1bc9b4eb59dd880cc14dc43ce854983989eaf
  sha_after = 98001423901a69f990c7e22394052dda6b88f7544ef02d7ecaf10ce27156544e
  status= {'completed': True, 'status_str': 'success'}
  outputs= {"461": {"images": [{"filename": "Qwen_image_2.1_00128.png", "metadata": {"height": 256, "kind": "image", "width": 256}, "subfolder": "", "type": "output"}]}}
t2i {"http_status": 200, "filename": "Qwen_image_2.1_00128.png", "bytes": 64716,
     "sha256": "6217d1666b66a89040bcdc0840ae4a7f69ae41dcb6bc2378a0adc83cf4cfd30a",
     "format": "PNG", "mode": "RGBA", "width_x_height": "256x256"}
```

判据逐项：
1. **提交图读回 switch 滚 true**＝`/history/df0348ef…` entry.prompt[2]（门面入栈图＝注入后提交宿主图）现读 `468.inputs.switch = True`✓
2. **窄注入 exact 现网直证**＝提交图（canonical sha `323ece04…`）vs 读回图（canonical sha `98001423…`）逐节点逐键 diff＝**恰一处**＝`('468.switch','false','true')`＝456.width=256／456.height=256／474.resolution=0 及其余全部键逐键零触（flatten diff 面全图闭集扫描）✓
3. **出图 256×256 像素现读直证＝症状端到端闭环**＝/view 取回产物字节流（64716 B·sha256 `6217d166…`）PIL 现读 **256x256**（PNG RGBA）＋门面 history outputs metadata `width:256, height:256` 双读咬合✓（修复前同拓扑出 1024＝票 §威胁实例背书 A 复测五任务）
4. 响应面＝200＋键面 `{prompt_id, node_id}`＝与式②响应键面同形对等✓
5. `/queue` 现态＝pending→清空两拍收敛（`t2i_queue_polls.json`）＝任务入队执行事实链在册。

## 式② edit 形态＝PASS（逐值）

```
[edit] submit status=200 body={"prompt_id": "a738c99353bb46d8880846e3d6fd3fb5", "node_id": "a738c99353bb46d8880846e3d6fd3fb5"}
edit byte_equal= True switch= False diff= []
  sha_before= d064fd33d11b3af4a663b22e796f1ee96c72cfb8a34a27f8af3d626564a6ce69
  sha_after = d064fd33d11b3af4a663b22e796f1ee96c72cfb8a34a27f8af3d626564a6ce69
  status= {'completed': True, 'status_str': 'success'}
  outputs= {"461": {"images": [{"filename": "Qwen_image_2.1_00127.png", "metadata": {"height": 2144, ..., "width": 1600}, ...}]}}
edit {"http_status": 200, "filename": "Qwen_image_2.1_00127.png", "bytes": 6368987,
      "sha256": "4bd0b2953b7554034fb031db7db3bd25379bf5bea023bc1feab881fe6dbfc37f",
      "format": "PNG", "mode": "RGBA", "width_x_height": "1600x2144"}
```

判据逐项：
1. **提交图逐字节对等（零注入直证）**＝提交前夹具 canonical sha256 `d064fd33d11b3af4a663b22e796f1ee96c72cfb8a34a27f8af3d626564a6ce69` vs 读回图 canonical sha256 **同值恒等**＋逐键 diff＝`[]`✓（wf_sig 对拍替代面＝票面 G5② 白纸「可用 wf_sig 哈希对拍」＝本席以全图 canonical sha256＋flatten 逐键两读双证）
2. **switch 维持缺省 false**＝读回 `468.inputs.switch = False`＝参考图激活判定（`_size_ref_active` 同 host `not (ref_imgs or images)` 语义）现网生效（非仅守卫夹具面）✓
3. **响应零变**＝200＋键面 `{prompt_id, node_id}`＝与注入前形制（式①同键面）对等；计量面零触沿制（注入只动 switch＝本格 switch 未动＝计量读面键值天然零变）。
4. 出图 1600×2144＝resolution=0「跟随参考图自身尺寸」语义正常表现＝观察项不入判据（编辑档语义零扰动旁证）。

## 佐证臂（不入判据·随登）

- **守卫册当轮复跑**＝插件仓 `tests/facade_size_semantics_guard_selftest.py` 现跑（网关运行解释器）＝**GREEN 13/13 exit 0**（F0 签名 756abb3379418a3d 自证＋J1-J7＋E1＋A1＋A2＋D1＋T1）＝票 G1 面在本窗再现绿；J7 warn 行格（现网不强制复现＝票面白纸）在册绿。
- **注入腿运行载体现读**＝主仓转递面 `gateway/plugins/comfy_split/comfy_gateway.py` :812-867（`_SIZEINJ_*` 三常量＋`_size_ref_active`＋`_size_semantics_apply`）＋:2341-2353 受理链调用点（weights_gate 后、Job 入栈前＋fail-soft 壳）在场＝与插件仓 `71f7231` 语义对位（转递面＝MMDINT 工序①转递腿在册链路）。
- **申报面滚更在位**＝主仓转递面 `plugin_declaration.json` :8 现读＝含「use_custom_size 派生腿窄注入（qwen 合并档 t2i 形制滚 468.switch 一字段）」段＋rev-OBSFACE 两 GET 前缀追加段（后段＝OBSFACE 票载荷＝非本票面＝沿册识别不判扰）。
- **权重闸在册旁证**＝主仓转递面 `gateway_weights.yaml` :90-93 qwen 三枚实名在册（unet/vae 族）＝夹具三 loader 过 `_weights_gate` 无拒发（两式均 200 直证）。

## 如实登记（不改判据结论）

1. **本席驱动首轮解析缺陷（夹具侧·非生产面）**＝首轮 `/history/<pid>` 返回体＝history entry 本体（非 pid 包裹层），驱动 `hist.get(pid)` 取空致首轮读回 canonical 工件落 `{}`（sha `44136fa3…` 痕迹留 `driver_stdout.log`）；当轮即以已存 `*_history.json` 原始工件重解析补正（原始响应工件未二改），补正后两式读数如上＝补正前后两式提交响应/prompt_id 零变＝重跑提交零必要。责任＝本席夹具面。
2. **t2i 执行速度观察**＝t2i 任务提交后 ≤5s 即入 history（256×256·25 steps·模型驻留热态）＝`t2i_queue_polls.json` 两拍在册＝非异常。
3. **生产日志观察面沿主理在册**＝现 config 态 legacy engine 块被 roster 置 OFF＝`grace not applicable` 行不出现＝非回归（WDGRACE 换代窗收口在册＝本席不重开该面）。

## 工件清单＋哈希（`.scratch/TK-UNIGW-SIZEINJ-20261214-1/g5/`·gitignored 直证＝`.gitignore:13 .scratch/` check-ignore 命中）

| 工件 | sha256 |
|---|---|
| g5_driver.py | `44ed2a6fce0cb8bf60d21e6895b0efbe63f1e2a47c23811e0387895e73c1fc4f` |
| driver_stdout.log（含首轮误读痕迹＝登记①佐证） | `172db533a975e76a866fb677a97e32ebdaf0274106ca1bdd5d3541c0bb8d9cbd` |
| t2i_fixture_canonical.json | `323ece046268836568123483b4c1bc9b4eb59dd880cc14dc43ce854983989eaf` |
| t2i_readback_graph_canonical.json | `98001423901a69f990c7e22394052dda6b88f7544ef02d7ecaf10ce27156544e` |
| t2i_submit_response.json | `71bdb66fcbb941e0d2c360ac32a7425b99b409d6043eb8a073e19219d2e651b8` |
| t2i_history.json | `38414d403ff9b5fd26b0faa8b093efeb1b729f2ecbb763d424b7ec06683b96a5` |
| t2i_queue_polls.json | `65c58c892f6e7b908c68f1953b175ae134b38a1682fe3a3bd41f9b8061fe920a` |
| edit_queue_polls.json | `dc96d817dfa76765f02ff6ee2220ba6777be31763eb1b6b8f8c919c59b374c0e` |
| t2i_output_file.png（Qwen_image_2.1_00128.png） | `6217d1666b66a89040bcdc0840ae4a7f69ae41dcb6bc2378a0adc83cf4cfd30a` |
| edit_fixture_canonical.json ＝ edit_readback_graph_canonical.json（逐字节对等直证＝两文件同 sha） | `d064fd33d11b3af4a663b22e796f1ee96c72cfb8a34a27f8af3d626564a6ce69` |
| edit_submit_response.json | `31cf6d82760a7dda27fc9512e59edbf73220757ebbf20d33004cc5dbe7954e8b` |
| edit_history.json | `d131cc85d418b2150b37a35cd8504333869f89b155e32d0020ced551a98f304e` |
| edit_output_file.png（Qwen_image_2.1_00127.png） | `4bd0b2953b7554034fb031db7db3bd25379bf5bea023bc1feab881fe6dbfc37f` |
| output_pixel_readout.json（PIL 现读两式） | `7e76871d9c7b095e7e1d9310ba20e1286a258890e77e208514a083638aea550f` |
| objinfo_alignment.json | `82fa15abd19a37cfc128600ea66975a47dbf0095f0cd27c15f0aa437206b8cd4` |

## 哈希链

- 被验载荷笔（插件仓）＝`71f7231041590de7adeb03be3f841c629b1a6589`
- 票面件（插件仓 `.collab/tickets/TK-UNIGW-SIZEINJ-20261214-1-size-inject.md`）sha256＝`a2e73649cfb8ed0a92e0c8929b583ed49027b4742ed28d6d0c986a26d43dcfdf`（当轮现算）
- ← 本件 sha256＝落盘实算（值随投递消息报＝链尾当轮以实算为准）

## 席位纪律行

- 判词归签字席：本件＝G5 格**验收结论输入件**（现网对读两型工件成物：取证工件节＋本席人类亲读逐值）；票级终判/签链/收口（登记件＋DECISIONS＋MANIFEST＋commit）归主理＋对应签字席＝本席不自写自判＝本件落盘**不 commit**。
- 写域＝本席唯一授权写入＝本判词件（`.collab/audits/`）＋`.scratch/<票号>/g5/` 夹具工作物（gitignored）；**零代码/零 config/零票面触改**（全读取＋只读命令＋夹具提交）；生产进程零杀零重启（8080/1101 只读）。
- 禁检索自救申报＝上下文＝任务内自包含件＋票面/守卫册/注入腿代码现场现读＋受控查证工序步（节点类名/权重实名＝object_info 现读对齐＝票内现网对读本意）。
- 同席多实例＝本窗发现本席位并发第二实例即停手上报＝当轮未见。
- 临时工作物落位＝票根 `.scratch/TK-UNIGW-SIZEINJ-20261214-1/g5/`＝批毕候收口窗处置（本席留册不删＝证物链组成）。

（QA-ACCEPT-TK-UNIGW-SIZEINJ-G5·完）
