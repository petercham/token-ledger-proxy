# OPS-1217-EVTCLEAN-1 · 辅助验收窗残痕销账（维护票）

## ① 立项与定性
- 来源＝主理验收窗-REGCONSUME补窗-20261217「现场红线申报」段挂账：对拍产物两枚留 output 未删＋latent cache 桥缓存留 .work／桥缓存域。
- 收口登记-TK-UNIGW-REGCONSUME-20261217-1 六节「本票范围零遗留」＝该残痕属收口未销目，本票销账。
- 定性＝运维处置·零代码面·零配置面·零服务触。沿 dev-discipline §十一 临时工作物落位与清理纪律。

## ② 处置清单（三枚·逐一现读后处置）
| # | 物件 | 现读路径 | 处置 |
|---|------|---------|------|
| E1 | 网关路对拍产物 `image_minimax_h3_t2i_00007_.png` | `C:/Work/ComfyUI-cu130/ComfyUI/output/` | 先拷 `.collab/evidence/REGCONSUME-1217/` 存证（sha256 在册）→ 原枚移回收站 |
| E2 | 宿主路对拍产物 `image_minimax_h3_t2i_00008_.png` | 同上 | 同 E1 |
| E3 | 桥缓存 `data/comfy-split-leg/facade_cache/10b3e59ac60d_ab_av.safetensors` | `data/comfy-split-leg/facade_cache/` | 直移回收站（桥缓存＝可再生中间物，非证据件） |

## ③ 验收锚（QA 或主理现读）
- A1 存证两枚落 `.collab/evidence/REGCONSUME-1217/` 且 sha256 与处置前读数恒等；
- A2 output 目录 `image_minimax_h3_t2i_00007_/00008_` 零在位；facade_cache 中 `10b3e59ac60d_ab_av.safetensors` 零在位、`c44176c49b14_ab_av.safetensors`（他发在用）仍在位＝误删零发生；
- A3 回收站可回收两 png＋一 safetensors（非硬删）；
- A4 服务面零触证＝8080 pid 59744 恒等＋三实例队列零扰动＋真表/device_weights/key 两册 git 零差分。

## ④ 写域／deny
- 写域＝ComfyUI output 两枚指定文件（回收站）＋facade_cache 指定一枚（回收站）＋`.collab/evidence/REGCONSUME-1217/`（新建存证）；
- deny＝任何代码/配置/真表/key 册/服务进程；output 其余文件（含同时段 `*_00007/00008` 他族产物）零触；facade_cache 其余条目零触。

## ⑤ 形制与并发
- 维护票·轻工作量·无 PRD 无架构票（沿 OPS 先例）；
- 串行闸＝engineer 臂现被 REFWIRE（state 4）占用＝同席不并发：REFWIRE 收口后派 eng 实例；若主理判定纯运维可自执（无代码性质写入），须回执逐笔现读留账。
