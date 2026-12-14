# MFLAUNCH-COMPILE-TK-UNIGW-MMDINT-20261214-1-v1 · [M-F] 服务腿 launch 面值编译件

- 席位＝engineer（工程席·eng-mmdint-mf·一票一新鲜实例）·成文＝2026-12-14
- 票面真源＝`.collab/tickets/TK-UNIGW-MMDINT-20261214-1-mmd-kernel-integration.md`（票体四字段零改）
- 租约对钉＝leases.jsonl 2026-12-14 本席开工轮笔·lease hash `20e5f78e606ee4fad395080531e8c1c5283472ec1b1a8d1c64e6f4ee9fa62162`·countersign `architect:d9dd11e6ab8683f1`（族体 `9984a68aad027f36`）·path_globs＝[".collab/drafts/", ".collab/returns/engineer/"]（同票续租窄面＝M-F 写集零含代码面沿票 §② M-F 白纸「git 写集零含或 bat 一枚随裁」）
- 供料消费＝`EXT-2026-12-14-MFLAUNCH-SUPPLY-C2-v1`（C 仓 inbox 镜像件＝F-1..F-5 面值逐枚对读）＋`gateway/plugins/comfy_split/` 随迁 15 枚只读＋`tests/selftest_comfy_split_parity.py` P3 格 env 覆盖腿先例
- 性质＝**面值编译件**（非运行态落盘＝config.json 零写＝CT 两键未落形＝滚键归 CT 票后插件席票沿派工白纸）
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报

## 一、回环实口号择定（白纸登记）

**`8189`＝服务腿真实回环监听口（gate_serve 面值承载口）**

- 避让面现跑核＝8188（退役虚拟身份）／8080（内核 8080 在岗·pid 16512）／8787（llm-basalt 在岗）／1001·1101·2001·3001（comfy 宿主口·1101/2001/3001 现监听直证）／2000x（SD-webui 族）＝全避让；
- 附加避让＝`18080/18787`＝本仓 `tests/selftest_proxy.py` 固定测试端口族（PORTPREFLIGHT 票在册＝孤儿毒化先例在册）＝**不可用作常驻服务口**＝本席主动排除（派工避让单外的自加钉＝登记）；
- 择定法＝候选扫 `bind()` 现测＝8189/8288/18188/18288/18388 全 free，取 8189（与 8188 虚拟身份邻号＝运维可读性）；
- 冲突面 grep 现扫＝`8189` 在 `config.json`/`tests/`/`gateway/`/`*.bat` 零命中＝仓内零撞口；
- 起停自检后 `netstat` 现读＝8189 零 LISTENING（TIME_WAIT 残窗自散）＝端口占用零残留直证。

## 二、env 键逐枚面值表（服务腿进程真实读键＝launch 必配/缺省两列）

读键面现扫＝`os.environ` 全族 grep（comfy_split 十枚代码面现跑）＝消费键闭集与供料 F-3 咬合零差。

| env 键 | launch 面值（编译值） | 语义/消费点 |
|---|---|---|
| `COMFY_ROOT` | `C:/Work/ComfyUI-cu130/ComfyUI` | env.py:comfy_root() 显式钉稳（档案回落腿在岗＝双缺拒起＝显式钉沿供料 F-3 建议） |
| `GATEWAY_WORK` | `C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg` | **主仓侧独立台账目录**＝facade_task_metering.jsonl／facade_keys.json／facade_profile_events.jsonl／facade_cache/／bench_out/ 全落此；择 data/ 族＝本仓 .gitignore `data/` 域命中＝零明文/零运行态入 git 自证现跑；env.py work_dir() 自动 makedirs；与插件仓 `.work/` 台账分家＝两仓两账白纸 |
| `GATEWAY_PROFILE` | `C:/Work/Projects/token-ledger-proxy/gateway/plugins/comfy_split/gateway_profile.json` | 档案随迁副本落位（**待落盘件＝见 §三编译配方**＝本席写域外＝未落＝落盘归运行态滚键窗）＝指纹校验腿 profile.py 在岗 |
| `GATEWAY_TIERS` | 缺省不设 | 回落＝随迁冻结枚 `gateway/plugins/comfy_split/gateway_tiers.yaml`（blob 4fb23533 恒等·parity P1 钉）＝launch 用 `--role local-split` 指其现面（见 §四） |
| `GATEWAY_SAFETY_LINES` / `GATEWAY_WEIGHTS` | 缺省不设 | 回落＝随迁冻结枚（bf8a4b89／f7f73f8e）＝缺省即随迁面 |
| `PYTHONUNBUFFERED` | `1` | 控制台转录行缓冲（供料 F-1 沿登） |
| `--host`（旗） | `127.0.0.1` | **回环-only**＝LAN/公网零监听＝「只剩一个 8080」端口可见面兑现（票 L2 风险③白纸） |
| `--port`（旗） | `8189` | §一择定值 |
| `--role`（旗） | `local-split` | 档位表角色＝**零虚拟门声明态**（gen-image 档 vport {1101,1001} 在 L2 拓扑下必撞宿主自口＝见 §四判定） |

可缺省调参键闭集照登（launch 全不设＝缺省面值）＝`GATEWAY_TIER_WINDOW_S`(120)／`GATEWAY_AUX_WAIT_TIMEOUT_S`(120.0)／`GATEWAY_TE_GAP_SHRINK`(1.0)／`GATEWAY_METER_EXIT`(缺省关＝路由缺位 404；**整合链不消费＝内核计量出口＝`/ledger-metering` 居 collector_proxy 侧＝服务腿 meter 出口不启用**＝C3PICKET 收文笔「预钉 GATEWAY_METER_EXIT=1 即对位」只作登记级预钉不作本编译面值)／`GATEWAY_QUEUE_READ_TTL_S`(3.0)／`GATEWAY_YIELD_COOLDOWN_S`(120.0)／`GATEWAY_WANT_TTL_S`(60.0)／`FFMPEG`/`FFPROBE`(PATH 名)。

## 三、档案随迁副本编译配方（待落盘＝写域外＝配方随件）

随迁副本＝插件仓 `gateway_profile.json`（未跟踪运行档案·sha256 前 16 `dec80cddc544d8c4`／10900B）**两处摘除**后落 `gateway/plugins/comfy_split/gateway_profile.json`：

1. **`doors` 段摘空**（`doors: []`）＝唯一 LAN bind 行 `{vport:1101, bind:192.168.31.148, upstream:127.0.0.1:1101}` 摘除＝服务腿回环-only 硬面（L1 风险面「LAN door 随门面退役」兑现＝该 door 语义已归内核看护 guard_entries 直守宿主口）；
2. **`workflow_template` 键可保可摘**（现值指插件仓内 Roundabout workflows.local 路径＝绝对路径跨仓读通＝保＝零摘）。

配方直证（本席现跑＝临时工作物落 `.scratch` 用毕清理）：GPY 装载编译副本＝`profile.load_full()` → 指纹 `268f753a19098016bc4bd18a` 恒等＋`doors: []`＋**drifts 空**（机型指纹层零漂移＝GPU uuid 集/RAM/ComfyUI 版面对表过）＝形状/硬律层（含环回律 `_check_loopback_binding`）全过。编译副本 sha256 前 16＝`db2350ba253b4f1c`／10798B（落盘窗按此对钉）。

## 四、role＝`local-split` 判定白纸（门牌面数据判定＝零代码改动）

- gen-image 档（档案现 role）声明 vport 门牌 {1101, 1001}＝门面 door patrol 会尝试 TCPSite bind 1101/1001＝**L2 拓扑下 1101/2001/3001 归 ComfyUI 宿主自监听**（内核 guard_entries 直守＝watchdog 看护两级＝插件内部级）＝门面再开门＝撞口必败＋每拍重试刷屏＋gen-image 水位腿每 want 周期（TTL 60s）触 `nvidia-smi --query-gpu` 读数；
- local-split 档（yaml 现面在册档位＝「本地拆段调试形态＝换形前现档案形制（hosts A(D)/B(T+V)」）＝instances vport 俱 null＝**声明面零门**（A6 语义＝声明非拒＝零台账行）＋`gpu_wanted` 空集＝**水位/GPU 读腿构造性零触发**（`_tier_door_lines` 现读直证）＝与「自检全程 GPU/显存零触」诉求构造性咬合；
- 判定＝服务腿 launch 恒 `--role local-split`＝门面只持主门 8189（回环）＋lane worker 按档案 hosts A/B/V6 服务＋bridge supervisor 常连宿主 /ws＝**零虚拟门、零 LAN 面、零 GPU 读**；
- 档位表冻结枚零改（门牌选择＝launch 旗＝数据面消费＝N3「值不落代码」律镜像）。

## 五、起跑命令行面值（config 运行态消费形制）

launch cmd 面值（argv-list 形制＝与 config `guard_entries[].launch.cmd`／`guard_services[].launch` 消费形制同款＝watchdog `launch_guarded` Popen 不注 env＝**env 键必经 cmd 链内嵌**＝现跑直证）：

```
cmd = [
  "C:\\WINDOWS\\system32\\cmd.exe", "/c",
  "set COMFY_ROOT=C:/Work/ComfyUI-cu130/ComfyUI&& "
  "set GATEWAY_WORK=C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg&& "
  "set GATEWAY_PROFILE=C:/Work/Projects/token-ledger-proxy/gateway/plugins/comfy_split/gateway_profile.json&& "
  "set PYTHONUNBUFFERED=1&& "
  "C:\\Work\\ComfyUI-cu130\\python\\python.exe comfy_gateway.py --host 127.0.0.1 --port 8189 --role local-split"
]
cwd = "C:/Work/Projects/token-ledger-proxy/gateway/plugins/comfy_split"
```

- 绝对路径律＝GPY/cwd/env 值俱绝对（`C://` 清洗＝cmd 链内 `%` 无嵌套＝无转义债）；
- 控制台转录＝看护起进程时 std 面归 watchdog 侧 `guard-<name>.log` 先例形制（`launch_guarded` CREATE_NEW_CONSOLE 现腿＝无需 bat 层 `CGW_CONSOLE_LOG` 重定向＝供料 F-1 该枚不消费＝登记级减员）；
- `--no-pause` 旗族＝本体无该旗（argparse 面现读＝无消费臂）＝bat 层专属＝cmd 链形制天然免。

## 六、config 运行态两键面值（预编译＝滚键归 CT 票后插件席票＝本席零写）

契约 v1（rev-CTKEYS 转正笔 12d366a 现读）business_gate 可选两键的**预编译面值**＝供滚键窗直接消费：

```
"gate_target": "http://127.0.0.1:8188"   // 虚拟身份口（裁三＝申报身份在岗·无真实监听断言）
"gate_serve":  "http://127.0.0.1:8189"   // 服务腿真实回环监听口＝§一择定值
```

形状律对表＝两键俱「非空字符串·URL 带 scheme」＝伴随律 gate_serve 随 gate_target 在场＝过闸（X1 格形制）。

## 七、key 闸面登记（零明文纪律＝只路径＋指纹）

- 服务腿 key 台账运行态＝`<GATEWAY_WORK>/facade_keys.json`（形制真源＝随迁 keyauth.py `keys_shape_ok`＝fp8→label 平映射＋`_usage` 承载位）；**播种＝key 面动作＝归内核 keyauth 单源窗＝本刀零播种零明文**；
- 缺册态＝`keys_unset` 全拒（401 三段体·拒发不拒启动）＝**launch 不因此拒起**（供料 F-4 闸语义沿登）；
- **跨刀依赖呈报（登记级）**＝内核 8080 relay→服务腿转发面若不携 key header（Authorization/x-api-key），接线后 MMD 读面必 401（闸先于路由＝default-deny 全矩阵）＝relay 携 key 归 CT 接线/G4 换码窗射程＝本席只呈依赖不擅扩面；
- 自检用 key＝`.scratch` 种籽（`secrets.token_hex(16)` 临时＝fp8 `6e99e48c`＝用毕随 scratch 清理）＝**非真实 key**＝零入仓。

## 八、bat 裁词（YAGNI 裁＝**不立项**）

裁＝**不立 bat**。理由白纸：① 服务腿起停消费方＝内核看护链（config launch cmd 面值＝§五 argv 链＝bat 无附加价值）＋人肉入口＝§五命令行原样可贴；② bat 立项＝仓根新增白名单件＝须走 STRUCTURE 白名单誊录＋租约扩面＝YAGNI 默认不立沿票 §② M-F 行；③ **launch 面值归 config 运行态消费形制**（白纸登记＝gitignore 域 `config.json` 滚键窗落＝沿 SIZEINJ 先例＝本件 §五＋§六即落料）。

## 九、自检读数摘要（详读数在回流件 §③）

前台短命起停（GPY 起→三读数→taskkill 树杀→端口释放确认）＝**PASS**：
- `GET /system_stats` 无 key＝**401 key_unset**（三段体）＋拒行入账 `facade_task_metering.jsonl`（`{"leg":"reject_key","code":"key_unset","path":"/system_stats","method":"GET"}`＝sha256 前 16 `5b4f8a3c02aa8b5a` 取证）；
- `GET /system_stats` 带 key＝**200**（A 侧 1101 实读转发＝comfyui_version 0.44.2 读数在场）；
- `GET /facade/metering` 带 key＝**404 路缺位**（GATEWAY_METER_EXIT 缺省关直证）；
- `GET /ports` 带 key＝200 `{"gateway":{"port":8189,"bind":"127.0.0.1"},"dit_ports":[],"routable":false}`＝**零虚拟门直证**；
- banner＝`[facade] virtual port 8189 bind 127.0.0.1 -> A=http://127.0.0.1:1101 (D) B=http://127.0.0.1:2001 (T,V)`；
- 杀树后 8189 零 LISTENING＝端口释放直证＝零常驻；GPU/显存零触（local-split 声明零门＋水位腿构造性零触发＋GPU 读面仅 nvidia-smi 查询级＝本窗零调起＝bridge/lane 为回环 HTTP/WS 转发腿）。

（M-F 编译件完·代码域零写·config 零写·插件仓零写·零 commit 零 push·claim 零引用）
