# G-8 第一刀单提交回执

- 提交哈希：`5607d82c626e8398970a92a4475401ba5a47ab49`
- 三件清单：
  - M `plugins/comfy_split/split_gateway.py`
  - M `tests/selftest_comfy_split_parity.py`
  - A `plugins/comfy_split/registry_status.py`
- 确认结果：`git log -1 --oneline` 为 `5607d82 struct(g8-split): registry 状态/哈希面外移至 registry_status.py（TK-STRUCT-SPLIT-GW-G8-20261230-1）`；`git show --stat HEAD` 三件齐全、无夹带；`git status --short` 代码面（plugins/、tests/）干净；未 push。
