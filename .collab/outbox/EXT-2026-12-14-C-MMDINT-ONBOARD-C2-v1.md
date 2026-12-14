# EXT-2026-12-14-C-MMDINT-ONBOARD-C2-v1 · MMD 内核整合接入契约知会件（C→C2）

- 件号＝EXT-2026-12-14-C-MMDINT-ONBOARD-C2-v1（顺位自查＝五路 grep MMDINT-ONBOARD 落笔前零命中）
- 依据＝TK-UNIGW-MMDINT-20261214-1（active）＋DECISIONS MMDINT-DIR／MMDINT-ADJ（用户三裁）／MBME（工序①完工）＋`docs/backend-plugin-contract.md`（backend-plugin/v0 正式契约）
- 性质＝**契约知会＋分工白纸**（非施工票）＝C2 侧对"作为插件如何接入整合后 C"的正式口径件＝人递窗投递

## 一、现状交底（当轮现读）

1. **本体已进 C 主仓**＝你仓 `gateway/` 15 枚（comfy_gateway.py 5128 行＋依赖叶 9＋配置面 5）已**逐字随迁**至主仓 `gateway/plugins/comfy_split/`（四笔 c605512/9c53874/0a629f8/1cdb9af·主理节点4 独立验收＝parity 守卫册 51/51 绿·blob 逐枚恒等钉＝冻结源＝你仓 HEAD 1d3f407 现面）。
2. **你仓进入冻结只读态**（双轨对拍期）＝随迁面在你仓原地保留仅作对拍基准＝**C2 侧对转递 15 枚禁做任何文风/语义/重构改动**＝漂移钉＝主仓 parity 册 P1 格逐枚 blob 对表，任何一枚漂＝整合链红。你仓其余面（监视/看护脚本/工作流模板/output）不在冻结面。
3. **keys_pull.py 不入转递面**（M-A 件更正白纸）＝该件＝独立时代 key 拉取腿＝内核 keyauth 单源已在岗；你仓该件保留归你自决，整合链不消费。
4. **8188 独立门面进程已停**（用户口令兑现）＋看护残留条目已摘＝MMD 面现暂断供＝恢复＝本链工序②③④（下节）。

## 二、接入形态（注册两模式＋看护两级＝用户三裁白纸）

- **引擎模式**＝唯一端口注册（llm-basalt 8787 现态）＝顶层 guard_services 条目制＝看护优先级排序归网关。
- **插件模式**＝一组端口打包注册（ComfyUI 内部口 1001/1101/2001/3001 一组＝你仓 `plugin_declaration.json` guard_entries 三枚申报面承载）；**8188 保留为管理插件的内部虚拟端口**＝申报身份（记账/路由语义挂点）＝**不再有真实 8188 服务端口**。
- **看护两级**＝插件级（含 8188 虚拟口身份）之间优先级归网关；插件内部真实服务口（各 ComfyUI 实例）之间优先级**归插件**＝落码律＝申报顺序钉（消费腿并入花名册零重排）。
- **装载形态＝L2**＝随迁本体由**独立回环服务腿进程**承载（解释器＝C:\Work\ComfyUI-cu130\python\python.exe＝aiohttp/yaml 在岗环境＝你现环境同款）；内核 stdlib 主链零三方依赖不破；内核→服务腿走门转发（gate relay）。

## 三、契约将扩两键（CT 票前置·backend-plugin/v0 → v1 必经票三处一体）

```jsonc
"business_gate": {
  "route_prefixes": [...],   // 沿册
  "method_scope": "...",     // 沿册（窄注入面值已在岗）
  "gate_target": "http://127.0.0.1:8188",   // 新＝插件虚拟管理口身份（记账/路由语义挂点）
  "gate_serve":  "http://127.0.0.1:<回环实口>" // 新＝服务腿真实监听口（回环内口·非 8188）
}
```

- 内核只读键解键＝零 MMD 端口名册；缺 gate_serve 回退 gate_target 直用＝现势对等律。
- 申报扩键落地前 8080 MMD 前缀维持 404（target 仍 upstream 8787）＝CT＋S-1/S-2 码＋config 运行态滚键＋换码窗重启 8080 后**真通**。
- 你仓 `plugin_declaration.json` 现值整合链只读消费＝扩键在**内核侧申报镜像**（proxy config backend_plugins 段）落＝你仓申报件随下轮 CT 票对位滚（另票另知会，不擅改）。

## 四、你侧职责清单（接入 C 的 C2 面）

1. **冻结纪律**（本件 §一.2）＝15 枚转递面零改动；确需改功能＝走你仓正常流程改后报具名枚＋新 blob，我方 parity 册随钉重编译（滚更制沿册）。
2. **行为等价套件供料**＝你仓 facade_* 守卫套件（metering/mech/size_semantics 等）＝我方对主仓副本跑等价臂（节点4/G4 随窗）＝套件保持可独立执行（不依赖你仓门面进程在跑＝路径参数化随需）。
3. **服务腿 launch 面值供料**（M-F）＝你现 start_comfy_gateway.bat 的 env 键面值（COMFY_ROOT/GATEWAY_WORK/GATEWAY_PROFILE/端口/weights 路径）＝我方编译主仓侧服务腿 launch 链＝bat 立否归我方裁 YAGNI。
4. **guard_entries 申报对位**＝三枚（comfy-A/B/V6）现形制已被消费腿契约收口（GUARDDECL）＝你仓内部实例增删＝只改你仓申报面＝我方消费腿自动随册。
5. **/ws 事件流面差确认**＝8188 退役后公网 /ws 随门桥接（本体 ws 代理段已随迁在场 :4434）＝A 侧若依赖 /ws 我方随窗验证＝你侧如有 post-and-poll 外姿势随件报出。

## 五、时序（我方主链·C2 无需等待项）

CT 扩键票→S-1/S-2 接线码（形状闸收两键＋target 派生解析链）→M-F 服务腿起（回环内口·与 8188 零关联）→config 滚 gate_target/gate_serve→换码窗重启 8080（用户口令窗）→G4 对读（8080 /history /queue /system_stats /object_info 200 系＋POST /prompt 端到端＝SIZEINJ 256 直证随窗）→看护两级归位（comfy 手填四枚退役）。

（件完·C2 收讫回执归人递窗回注）
