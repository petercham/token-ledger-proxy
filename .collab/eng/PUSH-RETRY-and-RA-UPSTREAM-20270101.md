# PUSH-RETRY-and-RA-UPSTREAM 回执（2027-01-01）

- 席位：工程师（push-retry-ra）
- 本仓：`C:/Work/Projects/token-ledger-proxy`（origin `https://github.com/petercham/token-ledger-proxy.git`）
- RoundAbout：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout`（origin `https://github.com/0c0/ComfyUI-Roundabout`）
- 本回执落盘于工作树未跟踪状态，不进本次提交。

## 任务一：推送本仓 8fd76ad

基线现读：`git status --short --branch` → `main...origin/main [ahead 1]`，HEAD=`8fd76ad`（docs: YuE2 cover 补齐…），未跟踪两件 `.collab/eng/SHEETSAGE2-commit-return-20270101.md`、`.collab/eng/UPLOAD-INTERFACE-INVEST-20270101.md`。与派单描述一致。

- 第 1 次尝试（普通 `git push`）：**成功**，耗时 4 秒，输出 `56bc37d..8fd76ad  main -> main`，exit 0。未触发绕代理重试。
- 推送后 `git status --short --branch` → `## main...origin/main`，**ahead 清零**（仅余两件未跟踪文档）。

结论：8fd76ad 已推送成功。

## 任务二：两件未跟踪文档凭据扫描后入仓

### 凭据扫描（逐件）

扫描正则（大小写不敏感）：`password|secret|api[_-]?key|credential|bearer|BEGIN (RSA|EC|OPENSSH)? PRIVATE KEY`；另查 `token|key` 词形、赋值形 `(password|secret|api[_-]?key|credential|bearer|token)[:=]"…"`（≥6 字符值）、严格私钥头 `BEGIN [A-Z ]*PRIVATE KEY`、40+ 位十六进制串。

| 文件 | 字节 | 敏感词命中 | token/key 词形命中 | 赋值形命中 | 严格私钥头 | 40+ 位十六进制 | 判定 |
|---|---|---|---|---|---|---|---|
| `.collab/eng/SHEETSAGE2-commit-return-20270101.md` | 4743 | 2（第 38、39 行：该回执自报扫描表措辞） | 5（仓库名 `token-ledger-proxy`、自报扫描行等术语） | 0 | 0（宽松正则命中的第 35 行 `私钥标记（BEGIN ... PRIVATE KEY）\| 无命中` 为自报行） | 0 | **零真实凭据** |
| `.collab/eng/UPLOAD-INTERFACE-INVEST-20270101.md` | 19087 | 1（第 130 行：描述 `Bearer/api-key/x-api-key` 头名与比对机理，无值） | 8（`key 闸`/`X-Subscribe-Token` 等术语/头名，无值） | 0 | 0 | 0 | **零真实凭据** |

结论：两件均零真实凭据命中（命中均为术语、头名或自报扫描行，无凭据值），按规则入仓。

### 入仓提交

- 显式 `git add` 两件路径（未用 `git add .` / `git add -A`）。
- `git commit -m "docs: SHEETSAGE2 入仓回执 + 上传接口调查件"` → **新 HEAD=`fdfe9c2`**，2 files changed, 242 insertions(+)。
- 提交后 ahead 1；因任务一推送已成功，按规则推送新提交：普通 `git push` 第 1 次尝试即成功，耗时 2 秒，输出 `8fd76ad..fdfe9c2  main -> main`，exit 0。
- 最终 `git status --short --branch` → `## main...origin/main`，工作树干净，**ahead 清零**。

## 任务三：RoundAbout 上游核对（只读，未合并、未改工作树）

基线现读：`main...origin/main [ahead 4]`，HEAD=`0560e00`（preserve: local uncommitted changes pre-pull 20270101 (base bcc79aa)），工作树 `M weights.yaml` + 3 个未跟踪 `.bak` 文件。与派单描述一致。

- `git fetch`（普通）：**成功**，耗时 1 秒，exit 0，未触发绕代理重试。
- `git log --oneline origin/main..HEAD`（本地领先，4 个）：
  - `0560e00` preserve: local uncommitted changes pre-pull 20270101 (base bcc79aa)
  - `a538aaa` update
  - `bcc79aa` update
  - `aa3deb9` update
- `git log --oneline HEAD..origin/main`（上游领先）：**空，0 个**。
- `git ls-remote origin -h refs/heads/main`：**`291af8bfb3a9fbc904512d7c13117f0ac33e3e05`**（1 秒，exit 0）。
- 本地 `origin/main` 哈希 = `291af8bfb3a9fbc904512d7c13117f0ac33e3e05`，与 ls-remote 一致；`merge-base HEAD origin/main` = 同哈希（上游 main 是本地 HEAD 的祖先）。

### 特别核对：上游领先提交是否涉及 cover / yue2 / sheetsage / 注册表 / 工作流库

上游领先提交数为 **0**，无任何上游新提交可核——不存在上游 cover/yue2/sheetsage/注册表/工作流库相关改动。`HEAD..origin/main` 的 `git log --stat` 为空。上游 main 现顶提交为 `291af8b`（chore: manifest 同步 h3-playbook 2.8.2），其前为 `aef1092`（fix(skills): get_skills 组包时重读 manifest）、`31d896a`（chore: manifest 同步 h3-playbook 2.8.1），均为本地已含的祖先提交。

本地领先 4 提交 stat 摘要（仅供对照，非上游改动）：`0560e00` 改 models.yaml/nodes.py；`a538aaa` 含 models.yaml/weights.yaml/flux3 工作流；`bcc79aa` 含 models.yaml/audio_ace_step 工作流；`aa3deb9` 含 weights.yaml 等。本地领先提交信息未出现 cover/yue2/sheetsage 字样。

### 结论

- fetch 与 ls-remote 均连通成功（此前「上游超时无法验证」在本轮已消除）。
- **上游是否已推新版：已定谳——上游 main 停在 `291af8b`，本地领先 4 个提交，上游领先 0 个**；即上游未推任何新版，本地领先的上游全部内容。用户称「已推送最新权重/注册表/工作流库」与上游现态不符：那些领先改动仍只在本机 HEAD，未上 origin。
- 工作树核验未动：核对后仍为 `M weights.yaml` + 3 个未跟踪 `.bak`，ahead 4。

## 总回报

- 推送：8fd76ad 推送成功（普通 push 一次过）；新提交 fdfe9c2 亦推送成功，本仓 ahead 清零、工作树干净。
- 新 HEAD：`fdfe9c2`。
- RoundAbout：上游领先 **0** 个提交（本地领先 4，上游 main=`291af8b`）；fetch/ls-remote 均连通，无 cover/yue2/sheetsage/注册表/工作流库相关上游新改动。
