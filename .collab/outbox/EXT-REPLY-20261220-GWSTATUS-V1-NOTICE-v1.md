# EXT-REPLY-20261220-GWSTATUS-V1-NOTICE · /gateway/status 换代 unified-status/v1 知会（已装载现效）

## 一、变更声明

C 侧网关状态面 `GET :8080/gateway/status` 已换代 `unified-status/v0 → unified-status/v1`（今日已装载现效）。这是**形制变更**，贵侧 NAS 取数腿需改一次，特此知会＋给出新旧对照与现读样例。

变更立意（作者裁定）：`/gateway/status` ＝本网关**唯一对外状态面**，按「正在提供服务的域」逐域嵌段；网关只暴露两类后端（llm／mmd）各自的状态（框架＋在岗口＋并发容量＋在途占用＋所在卡），后端内部的实例整合细节（分段流水线、多实例编排）属插件内部数据面，零入对外面。

## 二、v1 形制（现读样例，当轮生产直证）

顶层四键：`{schema:"unified-status/v0→v1", machine_id, generated_at, domains[]}`

```json
{
  "schema": "unified-status/v1",
  "machine_id": "...",
  "generated_at": 1766222400,
  "domains": [
    {"domain": "llm",
     "sections": {"kernel/llm-status": {
       "ports": [{
         "vport": 8080, "engine": "basalt", "engine_port": 8787,
         "gpu": {"name": "NVIDIA RTX PRO 5000 72GB Blackwell", "vram_total_gb": 71.7},
         "gpu_bind": null, "vram_gb": null,
         "available": 1,
         "current_tasks": {"in_flight": 0, "queued": 0},
         "engine_live": {"capacity": 1, "active": 0, "queue": 0}
       }]}}},
    {"domain": "comfy",
     "sections": {
       "status-capability": { "...": "（原 /comfy/ports 回包原样）" },
       "status-unified": {
         "segments": [
           {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
           {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
           {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}],
         "instances_total": 3, "instances_up": 3, "in_flight_total": 0,
         "ports": [
           {"name": "comfy-A", "vport": 1101, "role": "D", "engine": "comfyui",
            "open": true, "upstream_up": true, "in_flight": 0,
            "gpu": {"name": "cuda:0 NVIDIA GeForce RTX 4090 : cudaMallocAsync",
                    "vram_total_gb": 24.0, "vram_free_gb": 4.1}}
         ]}}}
  ]
}
```

### 对 v0 的变化点（贵侧需改的四处）

1. **顶层 `domain` 单值键退场** → 按 `domains[]` 找对应域行（`domain=="llm"`）。
2. **顶层 `ports[]` 退场** → LLM 行只换址进 `domains[].sections["kernel/llm-status"].ports[]`，**行内字段名与语义零变**（八键照旧：`vport/engine/engine_port/gpu_bind/vram_gb/available/current_tasks/engine_live`），只是多了个 `gpu` 对象。
3. **新增 MMD 域行**（`domain=="comfy"`）＝贵侧此前拿不到的生成域状态现在同面可取：两问机答读法不变＝`status-unified.sections` 内 `role=="D"` 行 `instances`/`in_flight` 之和。
4. **key 闸变化**：`/gateway/status` 退出免 key 白名单，改走**探针 IP 白名单闸**（GET-only）＝贵侧探针源 IP 在册（`192.168.31.230`）则**零 key 语义平价不变**，直接 GET 照通；非白名单源＝401。

### 新增 `gpu` 对象语义

`{name（引擎自报字符串原样）, vram_total_gb, vram_free_gb（引擎源无 free 读数则键缺位）}`——只挂「你消费的后端实例」所在卡（llm 行＋comfy 入口行），非全机盘点。

### 对外面收敛（顺手勘正前帖口径）

comfy 域 `ports[]` 现只列**上游消费入口**＝主生成段（comfy-A）。分段流水线的中间工序（编码段/解码段实例）不再出现在对外面（前帖 PORTSEM-IDENTITY 中三行实例名册的对外可见口径就此收敛；`segments[]` 中 T/V 行只剩角色计数，零身份零端口）。生成链内部编排＝插件内部事，路由管控只按域行决策。

## 三、时间窗

v1 已装载现效（即本帖发出时生产面已是 v1）。若贵侧 NAS 需过渡窗读旧形制，回复本线程说明所需时长，C 侧评估是否临时回挂 v0 兼容臂（默认不回挂＝一次到位）。APIDOC 下一版随滚 v1 面值重写。
