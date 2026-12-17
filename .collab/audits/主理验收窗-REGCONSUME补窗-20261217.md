# 主理验收窗 · REGCONSUME 补窗（QA 收口条件①补采）· 2026-12-17 16:0x–16:3x HKT

窗语义＝qa5 判词（QA-DEFLIVE2-REGCONSUME-20261217.md）附带条件①＝「AC-1 活体锚与整图提交活体冒烟锚须以非参考图族注册名补采证成后方可落收口登记」。本窗补采＝两锚均证成。
现场前置＝8080 新码 pid 59744 在岗（未换码＝REGCONSUME 载荷已在位）；三 comfy 队列窗前置现读零在途（1101/2001/3001 全 0）；basalt/8787 零触。

## 选型（归因钉照 qa5 判词复现）
- 离线预检＝COMFY_ROOT 注环境后进程内现读渲染 h3c-t2i（注册面合并面 16 枚非参考图族之一，caps=text-to-image）：17 节点、零 LoadImage 腿、JSON 面零 `__REF` 字面、classify=split、_weights_gate 放行 None＝DEF-LIVE-2 案型（占位参考腿）零复现＝非参考图族条目对语义路可用直证（与 qa5「临时规避面存在」臂吻合）。
- 预检副产品如实登记＝进程内 import comfy_gateway 撞 gateway_profile.json 缺位 fallback shape 一行＋COMFY_ROOT 环境变量要求＝离进程装载面形制注记（不属验收面对象，不入缺陷）。

## key 面操作如实申报
- 首误＝把临时 key 种进 data/auth-keys.json（内核门面册）——/comfy key 闸实读插件运行册 data/comfy-split-leg/gateway_keys.json（插件侧 keyauth.keys_path＝env.work_dir 语义），误种册零入闸（拒行 invalid_key fp=c6baf0b9 两行在册＝闸 fail-closed 正常直证）；误种笔即时以 preseed 还原（git 现读零差分）；
- 正种＝同 fp8（ef2cb6c6·label 主理验收窗-REGCONSUME补锚-1217）两册各种一枚（两闸各自消费各自册＝两册并种为补锚窗形制，沿 SWITCHCTRL 窗「两册种用毕即焚」先例）；
- 收线＝两册拔除后＝运行册逐字节等 preseed（diff 零行）＋内核册 git status 零差分（内容 sha 对等自证）＋.scratch 临时 key 明文文件删除。

## 锚读数
- **整图提交活体冒烟锚＝证成**：POST /comfy/generate {"model":"h3c-t2i","params":{prompt,seed:424242,turbo_lora:1.0}} → prompt_id 10b3e59ac60d…；计量两行＝submit（reg_name=h3c-t2i、family=[minimax-h3]、kind_task=split、kind_w=[unet,lora,clip,vae]、steps=30）＋close（outcome=done、lat_s=36.2、legs=[["A",1101],["B",3001]]）＝语义路全链闭环＋三段路由多腿落实例直证（与 DEF-LIVE-2 四发 error legs=[] 对照＝缺陷归因面再钉＝非语义路整体不可用）。
- **AC-1 同图一致（活体）＝证成（视觉对等臂）**：同名同参同 seed 向宿主 1101 `POST /v1/images/generations`（background:pending 异步）对拍发 task 5212790e… completed；产物对＝网关路 image_minimax_h3_t2i_00007_.png ↔ 宿主路 _00008_.png；逐字节 sha 不等（451688B vs 456593B）＝分解：PNG 元数据 prompt 块天然不同形（网关路 B 腿走 latent cache 交接节 vs 宿主路整图原形）；像素面现算＝尺寸同 1296×736、RGB 同制、**max 通道差 2/255、MAE 0.0178、差值>8 像素占比 0.0**＝票面「逐字节/视觉对等」口径按视觉对等臂成立（split A/B 腿＋latent cache 重编码的末位舍入漂移量级＝非语义差）；两路 seed 回显恒等 424242。
- 顺收＝h3c-t2i 条目 capabilities 含 text-to-image 且零参考图槽＝语义路对「非参考图族」半数 60 枚查询键可用面活体首证（qa5 量化 61/121 不可用面的补集侧）。

## 现场红线申报
- 真表（models.yaml/models.local.yaml）只读零触；device_weights.yaml 零触；
- 计量册两行＋拒行两行为验收正常产物（在册追加，非生产流量）；
- 实例侧对拍发走宿主自家 REST（鉴权放行态＝OPENAI_GATEWAY_API_KEYS 空＝本机联调形制在册）＝宿主口零改造零写配置；
- 产物两枚留 output 目录未删（验收证据件）＋latent cache 10b3e59ab… 留 .work 桥缓存沿既有清理律。

## 追加窗（16:4x HKT）· C1 销账＝AC-2「内容真变换绑」臂补采证成

产品节点5签（product3）条件 C1 补采＝真热改一次（非 touch）全臂活体闭环：
- 前置＝三队列零在途现读＋models.local.yaml 基线 sha 431f1943… 在册＋preseed 备份＋8080 pid 59744 基线；
- 基线臂＝假名 c1-hotprobe-1217 提交＝403 not_in_registry 具名拒（改前拒放直证）＋registry 108 行；
- 增名臂＝models.local.yaml 追加探针条目（沿仓内形制：workflow image_minimax_h3_t2i/bindings/aliases 全格）→ ≤5s 查询面回显 111 行（+3＝名＋别名＋行展开口径）含探针＝回显随动直证；新名提交受理 200（c44176c4…）＝新名可提交直证；
- 摘名臂＝删除探针块 → ≤5s 旧名＋别名两查询均 403 not_in_registry＋回显回落 108 行零探针＝摘名拒放直证；提交发以 interrupt 即撤（GPU 敞口最小化，计量收口沿册）；
- 收线＝8080 pid 59744 恒等（全程零重启）＋models.local.yaml cp 级还原逐字节等 preseed（sha 431f1943… 恒等＝注：Python 文本重写臂曾致换行归一化漂移 c723c0dd…，即时以 cp 二进制还原纠正＝如实申报）＋临时 key 64d8e819 两册拔除＋拒拍复核 deadbeef 假 key 仍拒（闸在岗）＋明文文件删除；
- 结论＝AC-2 内容真变换绑臂证成＝产品签 C1 销账；至此 AC-2 由「证成（半）」升「全证」。

## 收口状态注（沿 qa5 附带条件三件）
- 条件①＝**本窗销账**（两锚证成）；
- 条件②＝DEF-LIVE-2 落缺陷账＋另开修复薄票＝挂主理下一笔（定级 P2 建议候裁沿 §18⑩ 归决策者）；
- 条件③＝stdout 无重定向观测缺口沿在册观察（本窗冒烟一次通过＝未触发归因受阻＝盲区仍宣在位）。
- REGCONSUME 状态机迁移链＝候收口登记笔（DEFECT 账挂链＋文档随滚归主理闸）。
