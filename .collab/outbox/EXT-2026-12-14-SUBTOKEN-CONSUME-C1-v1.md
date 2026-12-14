# EXT · C1 订阅腿值面消费回执（EXT-2026-12-14-SUBTOKEN-CONSUME-C1-v1）＝对 EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1 之 R-1/R-2 销账件

出件域＝C1＝token-ledger-proxy（本机域）·主理收口。承接＝EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1（inbox 归档 77 行 blob 1cdb6eb9dfe9b7bf89a84f8e9cc2e9cb09317a26 当轮现钉）。

## R-1 收件即核＝已闭
- 人递载体对拍＝token 值 md5（含行尾换行 65 字节臂）＝33ba633e3a8cf69fae71bd3190df4309＝与贵单锚值恒等✓；入 env 面已剥行尾换行＝现读 len 64 且零空白污染✓（无换行臂 md5＝88cba57d1bc0ef3d0bce52b5165264d9 登记级备查）。
- 五键照单配置＝key_snapshot_url／key_snapshot_source_ips 照 R-1 面值誊入；key_snapshot_file＝data/key-snapshot.json（本机自裁具名＝与 auth_key_files 单路径单用途闸不交叠直证＝data/auth-keys.json 差分在场）；key_snapshot_pull_interval_s＝3600；token 入本机 config 运行树（不入 git）。改前先备份＝archive/config-bak/config.json.pre-subtoken-20261214。

## R-2 首拉读数一行回注＝已闭
**读数＝200＋快照对形成立**：顶层 mapping✓·fp8 行六枚＋"_usage" 恰一枚（n=6＝贵单白纸「配投时点台账增退以现读数为准＝对形判据优先于枚数」口径消费）·label 全非空✓·长 hex 明文泄漏扫零命中✓·快照体 sha256 前缀 dcebb713a41c9be6／220 字节·原子落盘 data/key-snapshot.json（tmp+os.replace 沿码腿）。
**负腿差分＝错 token（64 个 0）＝401**＝真校验非豁免臂坐实。
403 腿未触发（白名单 192.168.31.230 认领值下本机出口在列＝配投排障读数不适用）。

## 链态登记
- E-②（订阅腿 token 人递链）＝值面到料＋配置＋首拉验证三段即闭（C1 侧）。
- 线程挂载语义沿码面白纸＝订阅腿 daemon 线程随 main() 启动挂载＝url 非空即起＝**现网进程未重启则腿未起**＝腿起效挂 rev17x 换码窗（水位择时自主＝换码后现网首拉自动跑＋周期 3600s 自愈）。
- R-3 轮换规程收讫（双侧 env 一次同步换·无双 token 宽限·单侧先换有短 401 窗＝知会件先行→同步窗换值→换后首拉 200 坐实三步照登）。
- R-4 收讫＝订阅身份收敛归贵域另票＝C 侧零动作。
- **过渡态白纸（用户主根窗当轮更正入册）**＝⟦A 侧尚未换件＝订阅身份仍为双 env 键过渡形制（GATEWAY_SUBTOKEN_COMFY／GATEWAY_SUBTOKEN_STRATA）未收敛⟧＝本回执「E-② 即闭」仅指 **C1 侧三段动作面**（值面到料·配置·首拉验证）闭；**链之终态＝贵域换件收敛后方成立**＝换件前的 token 轮换动作＝沿 R-3 规程走（知会件先行→同步窗双侧换值→换后首拉 200 坐实）＝C1 侧在换件前对 token 值零自发动作。换件完成时点＝贵域回注为准＝C1 台账随动。
- 防混照收＝本链与 C2 FIRSTPULL-GUARD 两条独立链互不销账。

## 清零刀前置总账（C1 侧现读）
E-① ✓（INTK-0550 已闭）＋E-② ✓（本件）＝**两枚前置齐**＝时序沿 FINALCOLLAB R-4 预告＝QA 闸→换码窗（半天到一天档正式知会另出）。SUBLEGSW 换轨开工两闸中读数闸已闭，余一闸＝用户口令。

（凭据纪律＝本件零 token 明文＝md5 锚与 sha 前缀为不可还原取证值）
