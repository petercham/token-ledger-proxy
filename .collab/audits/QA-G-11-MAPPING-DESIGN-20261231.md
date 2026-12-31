# QA 盲审结论：G-11 实例段别映射设计件

G11-DESIGN-QA: PASS

- 审查对象：`.collab/architect/G-11-instance-segment-mapping-design-20261231.md`（8853 字节）
- 审查方式：盲审——独立现读 `config.json`、`plugins/comfy_split/gateway_tiers.yaml`、`plugins/comfy_split/split_gateway.py`、`plugins/comfy_split/cond_split.py`、`plugins/comfy_split/stage_timing.py`、`docs/STRUCTURE.md`、`.gitignore` 后逐条对位，不采信设计件自述。
- 审查边界：只读审查，未改任何代码、配置、文档正文，未重启服务，未碰凭据。

## 逐项核验（现读事实）

1. **config 映射三行**——一致。`backend_plugins[0].guard_entries` 现读：comfy-A/1101/family comfyui/use=generation/role=D/model=comfyui/enabled=1/launch `start_comfyui.bat --no-pause`（cwd `C://Work//ComfyUI-cu130`）；comfy-B/2001/role=T/`start_comfyui_tv.bat`；comfy-V6/3001/role=V/`start_comfyui_vae.bat`；`status_exposure.expose` 仅 `[comfy-A]`；`launch_flags_mirror` 三键齐。设计件 §二-1、§四草案三行与之逐字段吻合。
2. **comfy-1001**——一致。`guard_services` 现读：comfy-1001/1001/family comfyui/use=video/role=dit/model「Spark-H3 DiT (sm120 build, Pro5000；LLM 下岗后上岗)」/enabled=0/launch `start_comfyui_pro5000_dit.bat`。设计件 §二-2、§四「非段别实例」行、§五处置与之吻合；llm-basalt/llm-strata（8787）确不属段别映射。
3. **gateway_tiers.yaml**——一致。`gen-image` instances 现读：1101 vport 1101、2001 vport null（注释 23-32 明示 no door＝不可路由/不可注册、准入名单与看护仍覆盖）、1001 vport 1001；**3001 不在任一档内**；`local-split` 行 41-50 注释「换形前现档案形制（hosts A(D)/B(T+V)）」、1101/2001 双 vport null。设计件 §二-3、注记②③④如实；§八-1 另如实登记档位表头注行 16「{1101,2001}」与 instances 三枚不符。注记⑤「档位表与 config 的 use 口径差异」属实（tiers 未含 use 字段，1001 在 gen-image 档内而 config use=video/enabled=0）。
4. **段别语义出处**——属实。`split_gateway.py:139-147` 现读：行 139-141 注释「D=DiT 主生成段 1101、T=TE 段 2001、V=VAE 段 3001」，行 145-147 `D_URL/T_URL/V_URL` 默认端口同序。`cond_split.py:2`「T图(TE) + DV图(采样+解码)」、`stage_timing.py:15`「TE / 采样 / VAE 解码 / 封装压片」亦与设计件注记①所指一致。设计件明说仓内无单行展开「T＝文本编码」全称并采用口径——此自陈与现读相符，未凭空定义。
5. **落点自洽**——自洽。`docs/STRUCTURE.md` 现读 §七标题止于 §七.7「引用关系与权威面边界」（§七.6 防漂移机检、§七.7 权威面表「单向指针、禁止反向复制」）；全文件 grep `comfy-A|1101|2001|3001` 零命中（exit 1）。§七.8 增子节＋§七.7 权威面表增一行与体例一致；写域闭集仅 `docs/STRUCTURE.md` 一件、草案表为指针面（不复制启动命令全串/GPU UUID 全串，正文回 config/gateway_tiers）——裁定理由成立。
6. **§八未裁定三项**——确属超出 G-11 射程，登记如实：① tiers 与 config use 口径差异需裁归属，非纯文档映射表可定；② `split_gateway.py:8` 头注旧形制确为代码注释整改（现读行 8 确含「A = D @ 1101, B = T+V @ 2001」）；③ config.json gitignore 运行时件确属实（`.gitignore:4` + `git check-ignore` 命中），复核机制需后续治理票定。无应收在 G-11 却被踢出的内容：映射表、1001/local-split/3001/vport null 处置均已收在设计件射程内。
7. **验收清单可检性**——可检。八条均可由施工/QA 现读验证：config 逐行对位、1001 未入 T/D/V 列、local-split 仅历史注记、3001 缺位注记、2001 vport null 注记、语义出处指针、diff 仅 `docs/STRUCTURE.md`、grep 命中 §七.8＋§七.7 表含行。草案中 `enabled`/`use`/`role`/`launch 脚本名` 取值与现读一致，施工照录不引入新判断。

## 结论

设计件事实基线全部与现读一致，无必改项。施工按 §四草案照录即可；§八三项维持未裁登记。

观察项（非必改）：
- O-1：草案表「段别语义」列 T 行写「文本编码（TE 段，产出 conditioning）」——「文本编码」全称无单行出处，注记①已明说系采用口径；施工照录时须同步保留注记①，不得删改（草案已声明「不得删改口径」，在此重申）。
- O-2：设计件 §六-4 称漂移处置走 §七.6「先查代码后查文档」原则——§七.6 现读为「先查代码后查文档，禁止以改文档对齐代码掩盖代码漂移」，引用准确；但 §七.6 断言面为包边界机检，映射表漂移复核的触发机制仍待 §八-3 后续票定，设计件已如实登记，不构成缺口。
