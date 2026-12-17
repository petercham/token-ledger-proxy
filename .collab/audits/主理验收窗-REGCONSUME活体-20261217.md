# 主理验收窗 · TK-UNIGW-REGCONSUME-20261217-1 活体三锚 · 2026-12-17

窗口＝13:4x–15:5x HKT · 换码＝8080 旧实例 44956 → 看门狗自拉新码 59744（三队列零在途前置）· basalt/8787 零触 · 真表只读（touch 仅 mtime，内容 sha 前后恒等 431f1943/36c388ea 直证）· 临时 key 70a5b9a0 两册种用毕即焚 ✓

## 锚读数
- **闸面活体（AC-8 部分）＝证成**：无 key POST /comfy/generate＝401 authentication_error 谱系；册外名 definitely-not-registered-yoloe＝403 not_in_registry 具名面值。
- **AC-2 热读活体＝证成（半）**：真表 mtime-only touch→下一查询拍 registry 108 行零失稳（last-good 在岗）；8080 pid 59744 恒等零变对读 ✓。守卫拍「内容真变换绑」臂未单独采（touch 内容零改＝语义级兜底臂沿 QA R1 系在册）。
- **AC-1/AC-8 冒烟锚＝未证成，抓出案型 DEF-LIVE-2**（下节）。

## DEF-LIVE-2（新案型·呈 QA 复核）
现象＝语义路 POST /comfy/generate 受理 200＋计量提交行带 reg_name/legs 判定（kind_task=split 正常），但收口行 outcome=error legs=[] lat 0.3–1.0s，三发同形（686c7e97/f290a58b/3fbcfbbd/3d3cd0c4 四发），三 ComfyUI 实例 history 均无该 pid＝执行腿未落实例。
取证面：
- 离线复现＝闸判定 _weights_gate 对渲染图返 None（放行正常）；qwen-image-2.1 条目 bindings 无 references 参考图腿映射（images.image_1..6 键提交可受理，六键全供仍同错）；渲染图含 L1-L6 LoadImage 占位 __REF_1__.png 缺输入臂；
- 首两发＝纯 t2i 参数无参考图键＝渲染图带占位图腿＝实例侧 LoadImage 找不到文件概率高；但四发收口 0.3–1.0s 即 error＋history 无痕＝拒在更前段（未及实例执行或提交即败）；
- 网关门面 stdout 不可达（换码后新进程 stdout 落点＝cmd 控制台未重定向＝既有观测盲区，沿 12-16 呈拍面「stdout 直证」旧案型），无法从日志钉拒因。
定性待定＝候选三臂：①渲染图对 h3/参考图族 workflow 缺 input 供给腿（我方渲染腿完备性缺口）②拆分执行器对 reg 路 job 入栈后执行段抛错（fail-open 收口 error）③qwen-image-2.1 属 h3 参考图族 workflow（L* 腿）本身非 t2i 语义＝条目选型与提交参数不合＝注册条目内容质量归上游（票三问③「取到就能用」面）。
主理处置＝活体冒烟锚记「未证成」，不硬采；建议 QA 追加复核窄单定性＋缺陷定级。

## OBS 顺收
- OBS-1 量化沿 QA 在册（81 vs 48 差集＝observe_family_book 监测面在岗，本窗零 observe 红行触发于冒烟四发）。
- 网关门面 stdout 无重定向＝冒烟错因归因受阻＝观测面缺口登记（沿状态面呈拍①同族）。
- 复现窗夹具 .scratch/rc-repro 已清算（trash 通道一次失败＝gitignore 区手工通道候清，账面无涉）。

## 现场红线申报
- config.json 生产零触；8099 临时实例未成（lock 判重＝另一代理在册）＝复现改离线进程内臂；
- parity 55/55 复绿直证；真表 sha 恒等；key 用毕即焚。
