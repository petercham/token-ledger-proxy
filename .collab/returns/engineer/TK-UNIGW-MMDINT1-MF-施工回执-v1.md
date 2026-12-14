# 完工回传（回流四型＝完成）TK-UNIGW-MMDINT-20261214-1 子刀 [M-F] 服务腿载体刀

## 回流头

- 票 ID：TK-UNIGW-MMDINT-20261214-1（子刀段位 M-F）
- 席位 ID：engineer（eng-mmdint-mf）
- 实例 ID：eng-mmdint-mf（一票一新鲜实例＝M-B..M-E 旧实例 eng-mmdint 未复用＝新派新实例）
- 回流态：完成
- 迁移登记：state-transition.py --return-type 完成（4→5 归主理窗登记＝本席回流件随件呈请；本席无 ledger 写权＝不手改账本＝如实呈）
- 完工 HEAD：`d109871`（起笔现读 `650d1db`＝派工钉 9519382 后两笔＝CTKEYS 系他席笔在链＝非本席笔＝如实照登）
- commit：**零施工 commit**＝本刀 git 写集零含（票 §② M-F 白纸「git 写集零含或 bat 一枚随裁」＝bat 裁不立＝产出全落 .collab md 面＝untracked 随主理记账沿 MB-ME 先例）

## ① 完成范围

- **launch 面值编译件**＝`.collab/drafts/MFLAUNCH-COMPILE-TK-UNIGW-MMDINT-20261214-1-v1.md`＝env 键逐枚面值表（必配三枚＋调参闭集照登）＋起跑命令行 argv 面值＋回环实口 `8189` 白纸登记（避让面现跑核＋18080/18787 测试端口族自加钉排除）＋档案随迁副本编译配方（doors 摘除＋指纹校验直证＋sha256 前 16 `db2350ba253b4f1c`）＋`--role local-split` 判定白纸＋config 两键预编译面值（gate_target=8188 虚拟／gate_serve=8189 实口）＋key 闸面登记（只路径＋指纹零明文）＋**bat 裁词＝不立项**（launch 面值归 config 运行态消费形制白纸）；
- 供料对读＝`EXT-2026-12-14-MFLAUNCH-SUPPLY-C2-v1` F-1..F-5 逐枚消费＝F-3 env 键闭集与随迁面 `os.environ` 现扫 grep 咬合零差；
- 租约先行＝leases.jsonl 本席开工轮笔·hash `20e5f78e606ee4fad395080531e8c1c5283472ec1b1a8d1c64e6f4ee9fa62162`·countersign `architect:d9dd11e6ab8683f1`·path_globs＝[".collab/drafts/",".collab/returns/engineer/"]（同票续租＝交集闸放行直证在 stderr 一行）。

## ② 未完范围／阻塞点

无（票面 M-F 射程全核销）。登记级两呈＝
1. **跨刀依赖呈报**＝服务腿 key 闸 default-deny 全矩阵（TK-KEYWL 终裁形制）＝内核 8080 relay 转发腿须携 key header 否则接线后 MMD 读面必 401（自检 R1 无 key 401 直证闸在岗）＝relay 携 key 归 CT 接线/换码窗（G4）射程＝本席不擅扩面；
2. **档案随迁副本落位待运行态窗**＝`gateway/plugins/comfy_split/gateway_profile.json` 现面不存在＝配方＋编译读数＋指纹钉已在编译件 §三随件（＝运行态滚键窗落盘件＝gitignore 域归属随落盘窗裁＝登记级）。

## ③ 验收自测读数（申报载体·结论权在 QA/主理面）

1. **短命起停自检＝PASS**（GPY `C:\Work\ComfyUI-cu130\python\python.exe` 起服务腿＝cmd /c set 链＝与 §五 argv 消费形制同款命令面）：
   - 起腿 1.31s 后 8189 监听起（netstat 行直证 pid 54784）；
   - `GET /system_stats` 无 key＝**401** `{"error":{"message":"no facade key provided","type":"auth_error","code":"key_unset"}}`（闸先于路由直证）＋台账拒行入账（`{"ts":...,"leg":"reject_key","code":"key_unset","path":"/system_stats","method":"GET"}`＝GET method 键形制沿 TK-KEYP0 终裁）；
   - `GET /system_stats` 带 key＝**200**（A=1101 实读转发＝os/ram/comfyui_version 0.44.2/required_frontend 1.57.6 读数在场）；
   - `GET /facade/metering` 带 key＝**404**（GATEWAY_METER_EXIT 缺省关＝路缺位直证）；
   - `GET /ports`/`/facade_status`/`/health` 带 key＝200/200/200＝`{"gateway":{"port":8189,"bind":"127.0.0.1"},"dit_ports":[],"routable":false}`（零虚拟门直证）；
   - banner＝`[facade] virtual port 8189 bind 127.0.0.1 -> A=http://127.0.0.1:1101 (D) B=http://127.0.0.1:2001 (T,V)`；
   - `taskkill /T /F` 杀树→**8189 零 LISTENING**（TIME_WAIT 自散）＝端口释放直证＝零常驻；
   - GPU/显存零触＝`--role local-split` 声明面零门（vport 俱 null）→`gpu_wanted` 空集→水位腿 `_gpu_free_mib_by_uuid` 构造性零触发（现读直证）＋服务腿本体＝纯 aiohttp 回环转发腿。
2. **档案编译副本校验**＝GPY 现读 `profile.load_full()`＝指纹 `268f753a19098016bc4bd18a` 恒等＋doors `[]`＋**drifts 空**＋环回律过。
3. **parity 防漂移钉复跑**＝`tests/selftest_comfy_split_parity.py`（GPY）＝**51 passed, 0 failed**（P0 15 枚闭集＋P1 blob 恒等 15/15＋本体 fc033632 在场）＝随迁 15 枚零改动直证＋`git status --porcelain -- gateway/ tests/`＝**空**（代码面零触）。
4. **插件仓冻结面复读**＝HEAD `16067be`（C2 侧他席笔前进＝非本席笔）＝`git diff 1d3f407..HEAD -- gateway/`＝**空**＝冻结源零漂移；`ls-tree` 钉 `fc033632…` 恒等；本席插件仓零写。
5. **解释器/依赖面值现跑**＝GPY `3.13.11`＋`aiohttp 3.13.3`＋`PyYAML 6.0.3`＝供料 F-2 恒等。

## ④ 边界申报

- 写域＝仅 `.collab/drafts/`＋`.collab/returns/engineer/` 两件（租约 path_globs 内）＝代码域/config.json/docs/插件仓/CHANGELOG/MANIFEST **零写**；
- 临时工作物＝`.scratch/TK-UNIGW-MMDINT-20261214-1/mf/`（自检脚本＋档案编译副本＋种籽 key＋台账工作目录）＝**用毕清理声明**＝回执出件后已删（`rm -rf` 现跑＝`.scratch` gitignore 域＝仓内零运行残留）；
- 运行残留＝服务腿进程树已散（tasklist 现读 pid 54784 不存在）＋8189 零监听＝零残留；
- 零明文 key＝种籽只居 scratch 临时件已随清＝仓面只路径＋指纹（sha256 前 16 指纹：档案源 `dec80cddc544d8c4`/编译副本 `db2350ba253b4f1c`/台账取证 `5b4f8a3c02aa8b5a`）；
- 零 amend／零 rebase／零 --no-verify／不 push；commit 零笔（本刀 git 写集零含＝无提交可带前缀＝如实呈）；
- 票体四字段零改；同席多实例零发现零并发；求助包零发＝全程零授权外阻塞；同类失败连发零（netstat GBK 解码崩一枚＝脚本面自修一次＝非授权外＝照登）；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

（完工回传·完成型·完）
