# G-11 设计件：命名映射表 `comfy-A/B/V6` ↔ `T/D/V`

- 票：G-11（治理盘点 `.collab/architect/治理盘点-落盘错位与分包模块划分-20261230.md` §⑥）
- 席位：架构席（设计件落盘；施工由执行席按本件落 `docs/STRUCTURE.md`）
- 日期：2026-12-31
- 性质：纯文档票。前置无。**本设计件只落 `.collab/architect/` 一件，不改任何代码、配置、文档正文，不重启服务，不碰凭据。**

## 一、射程与边界

**射程**：在 `docs/STRUCTURE.md` 建立「实例名 ↔ 端口 ↔ 段别」命名映射表，消除 `comfy-A/B/V6`（门牌名）与 `T/D/V`（段别名）两套命名互不可查的错位。表为指针面：正文真值回 `config.json` `guard_entries` / `plugins/comfy_split/gateway_tiers.yaml`，本表不复制启动命令全串、不复制 GPU UUID 全串。

**不在射程**：不改 `config.json` / `gateway_tiers.yaml` / 任何 `.py`；不裁定 §八所列发现项；不重启任何宿主。

## 二、现读基线（施工以此为准源，禁背记忆）

1. `config.json` `backend_plugins[0].guard_entries`（段宿主真相源，三条 `enabled` 均 1）：
   - `comfy-A`，port 1101，family comfyui，use=generation，role=D，model=comfyui，launch=`start_comfyui.bat --no-pause`（cwd `C://Work//ComfyUI-cu130`）。
   - `comfy-B`，port 2001，family comfyui，use=generation，role=T，model=comfyui，launch=`start_comfyui_tv.bat --no-pause`。
   - `comfy-V6`，port 3001，family comfyui，use=generation，role=V，model=comfyui，launch=`start_comfyui_vae.bat --no-pause`。
   - 同面另有 `status_exposure.expose` 仅含 `comfy-A`；`launch_flags_mirror` 三键齐（本表不誊录标志位正文）。
2. `config.json` `guard_services` 另有 `comfy-1001`：port 1001，family comfyui，use=video，role=dit，model=Spark-H3 DiT（Pro5000；LLM 下岗后上岗），enabled=0（候岗）。`llm-basalt` / `llm-strata`（8787）不属段别映射。
3. `plugins/comfy_split/gateway_tiers.yaml` `gen-image` 档 instances：1101（vport 1101）、2001（vport null）、1001（vport 1001）；**3001 不在档内**。`local-split` 旧档案注释「hosts A(D)/B(T+V)」、1101/2001 vport 均 null——历史调试形制，与现行三分口径出入，以 `guard_entries` 为准。
4. `docs/STRUCTURE.md` 已于 G-12 扩充为包边界权威面（§七，七子节止于 §七.7）；现读 grep `comfy-A|1101|2001|3001` **零命中**，映射表未建。

## 三、落点裁定

**裁定：`docs/STRUCTURE.md` §七 增一子节 §七.8「段别与实例映射表」；不新增映射件。**

理由：(1) §七 已是「包边界权威面＋真源指针」体例，本表同为指针面、体例可直接复用；(2) `docs/` 内新增独立件会与 §七.7 权威面表产生第二登记面，违 §七.7「单向指针、禁止反向复制」防漂移原则；(3) G-11 前置无、射程单文件，新增件的索引回指反而多一处漂移点。写域闭集＝`docs/STRUCTURE.md` 一件（§七.8 新增子节＋§七.7 权威面表增一行指针，同文件内）。

## 四、映射表草案（可直接施工，照录即可）

```markdown
### 七.8 段别与实例映射表（G-11）

实例名（门牌）↔ 端口 ↔ 段别（T/D/V）对照。门牌真值回 `config.json`
`guard_entries`（段宿主真相源）；`plugins/comfy_split/gateway_tiers.yaml`
仅佐证 1101 / 2001 / 1001 的门牌与 GPU 归属，3001 不在档内（见注记）。
段别语义出处指针见 §七.8 注记，本表不另立定义。

| 实例名 | 端口 | 段别 | 段别语义 | use | enabled | launch 脚本 | tiers 佐证 |
|---|---|---|---|---|---|---|---|
| comfy-A | 1101 | D | DiT 采样（主生成段） | generation | 1 | start_comfyui.bat | gen-image：vport 1101 |
| comfy-B | 2001 | T | 文本编码（TE 段，产出 conditioning） | generation | 1 | start_comfyui_tv.bat | gen-image：vport null（注记②） |
| comfy-V6 | 3001 | V | VAE 解码 | generation | 1 | start_comfyui_vae.bat | **不在档内**（注记③） |

**非段别实例（不在 T/D/V 映射内）**

| 实例名 | 端口 | config role | use | enabled | 处置 |
|---|---|---|---|---|---|
| comfy-1001 | 1001 | dit | video | 0 | 整机 DiT 候岗（Pro5000，与 LLM 共卡）；role 词 `dit` 非 T/D/V 段别枚举，**禁并入 T/D/V 任一列** |

注记（施工照录，不得删改口径）：
① 段别语义出处：`plugins/comfy_split/split_gateway.py:139-147`（D=DiT 主生成段 1101、T=TE 段 2001、V=VAE 段 3001）；T 段产出 conditioning 见 `plugins/comfy_split/cond_split.py:2`（T 图 TE）与 `plugins/comfy_split/stage_timing.py:15`（TE / 采样 / VAE 解码 / 封装压片）。仓内无一处单行展开「T＝文本编码」全称——本表采用此口径，语义正文回上述指针。
② 2001 `vport: null`：不对外露门、仅网关内派单（`gateway_tiers.yaml:10-11, 23-32`：无虚拟门＝不可路由/不可注册，准入名单与宿主看护仍覆盖）。
③ 3001（V6）不在 `gateway_tiers.yaml` 任一档位表内：门牌真值回 `config.json` `guard_entries`，禁由 tiers 反推。
④ `local-split` 档（`gateway_tiers.yaml:41-50`）为换形前历史调试形制（hosts A(D)/B(T+V)，双 vport null），**仅作历史注记**，与上表现行三分口径不并列、不构成并行选项；段宿主以 `guard_entries` 三条 enabled=1 为准。
⑤ `comfy-1001` 在 `gen-image` 档位表 instances 内（vport 1001）与 `config.json` use=video / enabled=0 候岗并存——本表按 config 处置为非段别实例，档位表与 config 的 use 口径差异登记为发现项（§八），本表不裁定。
```

§七.7 权威面表增一行：`| 段别与实例映射 | docs/STRUCTURE.md §七.8（门牌真值回 config.json guard_entries） |`。

## 五、处置裁定汇总

- **映射三行**：与 `guard_entries` 逐行对位（名/端口/role/use/enabled/launch 脚本名），段别列直接取 role 值。
- **1001 / comfy-1001**：单独成「非段别实例」行；config `role=dit` 与 T/D/V 段别枚举分属两套词面，禁混列；enabled 态以 config 为准。
- **local-split**：仅历史形制注记（注记④），禁与现行三分并列；`split_gateway.py:8` 模块头注仍为旧双宿主形制（A=D@1101、B=T+V@2001），登记 §八，不在本票改代码。
- **3001**：tiers 缺位如实注记（注记③）；`guard_entries` 为唯一门牌真值。
- **2001 vport null**：注记②照录 tiers 语义（无门、内派单）。
- **段别语义**：出处指针落到 `split_gateway.py:139-147` 等现读行号；T 全称无单行出处，本表采用口径并明说（注记①），不凭空定义。

## 六、施工说明

1. 执行席在 `docs/STRUCTURE.md` §七.7 之后新增 §七.8，照录 §四草案；§七.7 权威面表增一行。
2. 施工前置：grep `comfy-A|1101|2001|3001` 期望零命中（已现读确认），防重复建表。
3. 零改面：`config.json`、`gateway_tiers.yaml`、全部 `.py`、其他 `docs/` 件、仓根白名单文件一律不触；不重启任何服务。
4. 草案中 `config.json` 为 gitignore 运行时件——本表落入已跟踪文档后，`guard_entries` 漂移时本表须复核；漂移处置走 §七.6「先查代码后查文档」原则。

## 七、验收清单（QA 盲审＋施工验收）

- [ ] 映射三行与 `config.json` `guard_entries` 现读逐行对位（名/端口/role/use/enabled/launch 脚本名）。
- [ ] 1001 单独成「非段别实例」行，未入 T/D/V 任何列；enabled=0 候岗与 Pro5000 共卡注记在位。
- [ ] `local-split` 仅历史注记，未与现行三分并列为并行选项。
- [ ] 3001 tiers 缺位注记在位；未由 tiers 反推 3001 门牌。
- [ ] 2001 `vport: null` 无门内派单注记在位。
- [ ] 段别语义出处指针在位（`split_gateway.py:139-147` 等），T 采用口径明说。
- [ ] 写域闭集：diff 仅 `docs/STRUCTURE.md`（§七.8 新增＋§七.7 一行）；零改代码/配置/服务。
- [ ] 落后 grep `comfy-A` 命中 §七.8；§七.7 权威面表含段别映射行。

## 八、发现项与未决（超出本票射程，如实登记，不裁定）

1. `gateway_tiers.yaml` `gen-image` instances 含 1001（vport 1001），而 `config.json` `comfy-1001` use=video、enabled=0；档位表头注（行 16）称「{1101,2001}」与 instances 三枚不符——use/档位口径归属待裁，本表按 config 处置。
2. `plugins/comfy_split/split_gateway.py:8` 模块头注仍为旧双宿主形制（A=D@1101、B=T+V@2001），与 `guard_entries` 三分口径出入——代码注释整改另票。
3. `config.json` 为运行时 gitignore 件，`guard_entries` 非版本真值面；映射表与运行态配置漂移的复核触发机制待后续治理票定。
