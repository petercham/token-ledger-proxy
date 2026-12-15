# TK-UNIGW-EXPWLIST-20261216-1 · expose 臂 ports[] 行补 role 键＋白名单启用（A 三元组凑齐）

- Status: active（刀体＋随滚＋上线＋回执全落＝候 A 复探过账即闭）
- 开票: 主理记账 2026-12-16 07:2x（A 侧工单消费判完即开票）
- 来源件: .collab/inbox/EXT-2026-12-16-C-A-CGW-COMFYSTATUS-EXPOSE-WHITELIST-v1.md（R-1 显式启用身份外露／R-2 machine_id 面值通道确认）＝A 按 API-DOC v4 §2.9 预留正道申领＝非缺陷申诉
- 裁定依据: ADR-EXPVIZ-vport暴露面裁定-20261216 甲案在册在岗；本票＝白名单启用兑现＋暴露行补段别键（三元组=name+vport+role＝§2.9 白纸承诺，现码 expose 臂五键缺 role＝凑不齐＝缺陷钉）

## 要件一（工程席·刀体）
1. gateway/plugins/comfy_split/comfy_gateway.py `h_gateway_status` expose 臂：ports[] 行构造补 `role` 键＝值源 `_decl_roles_by_port()` 按 vport 对表直读（与段聚合同源）；role 缺位＝该键缺位＝缺位不猜不造第三态。行键序建议 name/vport/role/open/upstream_up/in_flight（六键）。
2. tests/selftest_termdom_rename.py T3j 重钉＝白名单命中行五键→六键（含 role=comfyui D 面值沿夹具申报面）；T3k 等其余臂零动。守卫册全绿交卷。
3. 码面零端口字面律沿册＝role 取值走申报面值，禁 1101/D 字面入码。
4. 内核面／其他文件零触碰；不 git 写（提交权归一＝主理）。

## 要件二（主理·随滚＋启用序）
1. 部署顺序硬律＝**先补 role 键上线，后挂白名单**（否则 A 启用后仍凑不齐三元组＝半途态）。
2. plugin_declaration.json 附挂 `status_exposure: {"expose": ["comfy-A"]}`（最小暴露＝D 段实例＝A 候选登记对象；B/V6 候 A 按名另申领）；config.json 镜像段同源随滚。
3. 装载器 (mtime,size) 缓存＝热改申报件下一次读面生效＝A 所求②热加载零重启天然满足。
4. 滚码窗沿三段序（看护 bind 直证在岗→只杀 8080→看护重拉）。

## 验收（节点4 另窗候排）
- 守卫册全绿（主理独立复跑）；
- 活体 /comfy/status（带 key）＝ports[] 恰含一行 {name:"comfy-A", vport:1101, role:"D", open, upstream_up, in_flight}＋segments[] 形制零变；
- 缺省态回归钉＝expose 摘除后 ports 键整键不出现（T3g 族在岗即证）；
- 回执 R-1/R-2 给值（落 outbox）。

## 回执要点（R-1/R-2 给值式）
- R-1＝有改动（role 键补齐 commit＋申报附挂）；生效时间＝滚码窗＋热加载即效；命中实例名清单=comfy-A（D 段）。
- R-2＝/gateway/status 免 key 稳定在岗（machine_id 面值=AI-Space002·同进程内存读毫秒级·无窗口约束）。
- 随账：A 件自哈希 d9982cfb 在 CRLF→LF 归一＋尾分隔行/空行裁净口径下吻合＝传输换行再归一非篡改；提示 A 侧哈希口径与主仓口径（哈希行之前全文含上行行末换行）存在归一差异。
