# backend_plugins 申报形制注记（随包分发面·config.json.example `backend_plugins` 键位）

- 票＝`TK-UNIGW-REG-20261213-1`（S-3 配套注记·键名＝票 §六 终裁甲 `backend_plugins`＝与契约名族 `backend-plugin/v0` 对称）。
- 本注记只教形制：**申报最小集只指不搬**——字段闭集的机器真源＝`gateway/plugin_registry.py::validate_plugin_declaration`（形状预检＋K-6 主钉码面），描述面真源＝`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§一（描述面真源另指＝本件不复制字段正文＝防三源漂移）。
- 字段增删必经票＝三处一体（契约文档＋注册校验器＋守卫册 `tests/selftest_plugin_registry.py`）沿契约 §五 :74 变更纪律。

## 装载与降格语义（一行沿册）

`config.json` 顶层 `backend_plugins`＝申报列表＝缺省缺位/空列表＝**零注册＝现势逐字节对等**。内核装载＝形状预检＋装载＋last-good 保旧（F-4 族）：config 读失败/JSON 坏＝保留上一有效申报集＋一行归因，永不炸服务；单条坏申报＝drop 单条。**K-6 同值律**＝`engine` 与每条 `guard_entries[].model` 字符串等同（双写同值禁漂移）；引擎名合法性内核永不判定＝词表自洽归插件自持（契约 §五 :75）。`guard_entries` 元素深度合法性归看护侧（watch-guard/v0 十六键闭集），两层各持不互侵。

## 样例申报一条（全占位路径·教形制·勿直接抄用）

```json
{
  "plugin_id": "c2-comfy-gate",
  "domain": "mmd",
  "engine": "<引擎名占位>",
  "business_gate": {
    "route_prefixes": ["/prompt", "/history"],
    "method_scope": "透传形状声明＝内核不改字节"
  },
  "observability": [
    {
      "section_id": "queue-depth",
      "source": "内存实时读数",
      "render_hint": "<内核 UI 组件名占位>"
    }
  ],
  "metering": { "row_schema_id": "mmd-task-equiv/v0" },
  "guard_entries": [
    {
      "name": "comfy-A",
      "port": 20005,
      "launch": {
        "cmd": ["<C2仓根>\\start_comfy_A.bat"],
        "cwd": "<C2仓根>"
      },
      "model": "<引擎名占位>",
      "enabled": 0
    }
  ],
  "env_profile_deps": ["<环境档案键名占位>"]
}
```

- 尖括号 `<...>` 均为占位：`<C2仓根>` 等替换为本机真实绝对路径后方可用；`engine` 与 `guard_entries[].model` 两处占位**必须填同值**（K-6 同值律）。
- `enabled: 0` 沿看护侧缺省语义注一行：本 example 面缺位＝开＝首装机不继承任何隐性受守条目风险条款沿 `guard-services-note.md`，装载映射归看护侧票。
- 样例申报形制**不落 example**（example 无注释位且申报含路径/前缀面＝防单机值入随包分发面）＝`config.json.example` 键位只写 `"backend_plugins": []`。
