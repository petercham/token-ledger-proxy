# TK-UNIGW-EXPWLIST-20261216-1 施工回执 v1

- 席位＝工程师席（eng-expwlist·一票一新鲜实例）· 租约＝`gateway/plugins/comfy_split/comfy_gateway.py`（h_gateway_status expose 臂行构造一处＋上方注释随滚）＋`tests/selftest_termdom_rename.py`（T3j 判钉断言行）
- 回流型＝**部分完成**（四型之部分完成：刀体两文件全绿落盘；parity P1 blob 钉随滚在主理租约外＝如实呈报待主理随滚＝见 §三）
- ANCHOR＝HEAD `5f0ffe3`（主理收账＋转正·EXPVIZ 刀二）起跑 · 载荷 commit＝主理收账滚码窗另择（本席零 git 写）
- 裁定真源＝ADR-EXPVIZ-vport暴露面裁定-20261216 §四.5 现读在册；票面＝`TK-UNIGW-EXPWLIST-20261216-1-expose-role-key.md`
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数）＝投递前对账槽行义务不适用＝如实申报沿 12-15/12-16 回执同判在册
- 回执落位呈报：主理受命文书指定 `.collab/receipts/`＝该目录现读不存在且不在历史回执册（近件均在 `.collab/returns/engineer/`）＝遵受命文书字面落位并新建目录，落位差异如实入报候主理裁

## 一、改动点位清单（文件×位置×性质）

### 1. `gateway/plugins/comfy_split/comfy_gateway.py`

| 位置 | 性质 | 内容 |
|---|---|---|
| `h_gateway_status` expose 臂 `prows.append(...)`（原 :4086-4088） | **行 dict 补键** | 白名单命中行由五键扩六键＝键序 `name/vport/role/open/upstream_up/in_flight`；`role` 值源＝已在场 `roles` 局部变量（`_decl_roles_by_port()` 返回值）按 `e["vport"]` 对表直读＝与段聚合同源；`roles.get(vport)` 缺位（None）＝该键不出现＝缺位不猜、不填默认、不造 "unknown" 第三态 |
| 该构造上方注释（申报外露臂段） | **注释随滚** | 补 role 键语义一行（与段聚合同源／缺位＝键缺位＝缺位不猜不造第三态）＝沿现注释风格中文 |

码面零端口字面律自查＝新码段无任何端口数字/段别词字面入码（`role` 只从 `roles` 对表值流转）＝刀体硬律 4 合规。

### 2. `tests/selftest_termdom_rename.py`

| 位置 | 性质 | 内容 |
|---|---|---|
| T3j 判钉断言行（约 :291-301） | **重钉五键→六键** | `set(prows[0])` 扩 `role`；role 等值断言取夹具申报面值＝`next(g.get("role") for g in decl_exp["guard_entries"] if g["name"]==行name)`（现读夹具 comfy-A guard entry `role:"D"`＝面值在场态＝钉等值；若夹具无 role 则 next 缺省 None＋六键集不成立即红＝两态判据自洽，读码判定＝现夹具在场态）；断言体零新增端口字面（1101 沿旧钉原位未新增） |
| T3j 上方臂注释 | **注释随滚** | 五键→六键措辞随滚（点名本票号） |

T3h／T3i／T3k 及其余臂零动（git diff 直证＝本册仅 T3j 行段＋其注释改动）。

## 二、自测读数（anaconda 口径＝`C:/ProgramData/anaconda3/python.exe` 3.11.5＋aiohttp＝OPS-1215-BATPY-1 缺省序真主；基座 python 无 aiohttp＝in-process 册必用此口径沿册）

| 册 | 读数 |
|---|---|
| `tests/selftest_termdom_rename.py` | **RESULT: 55 passed, 0 failed**（T3j 新钉 PASS＝六键含 role 直证） |
| `tests/selftest_comfy_split_parity.py` | **RESULT: 50 passed, 1 failed**（唯一红＝`P1 blob pin comfy_gateway.py`＝预期红＝见 §三） |

## 三、P1 blob 钉随滚＝主理随滚笔（本席租约外零触·如实呈报）

本次合法改码后 `comfy_gateway.py` 现值 blob 现算＝

- `comfy_gateway.py` `f031d82b0914102a605bcc62391bd445002160ea` → **`4332fdbdb9922b65a46a5eb07330f09abd4e9a60`**（raw＝LF 归一双态恒等现算直证）

`tests/selftest_comfy_split_parity.py` PINNED 表不在本票租约路径闭集＝本席零触碰（边界申明在册）。P1 该枚红＝改码后载荷与旧钉不咬合的**预期态**，非缺陷；沿 EXPVIZ2 刀一「载荷后现值现算滚更」先例口径归主理随滚笔随提交滚钉＝滚钉后 parity 应回 51/0。

同报：`tests/selftest_termdom_rename.py` 改后 blob＝`f354569c1b56ea11adaa2daff02c6ef3614ecc6d`（该册无 pin 钉＝仅入提交链对账面）。

## 四、边界申明与零触直证

- 只写租约两文件＋本回执一件＝`git status` 直证改动面恰两枚 tracked 文件；
- `plugin_declaration.json`／`config.json`／契约／APIDOC／parity 册全零触碰（归主理随滚）；
- 零 git 写（无 commit/amend/rebase）；
- 刀体要件 1-4 全部落码；要件外＝parity 重钉呈报如上。
