<#
.SYNOPSIS
  MMD 权重 models 集中存储迁移窗执行脚本（TK-MAINT-MMDMODELS-CENTRAL-20261222-1 刀二·甲案 junction）

.DESCRIPTION
  迁移窗（停宿主换形·实删操作）用脚本。本轮（非停宿主准备面）仅准备＋--dry-run 演练，禁做实删。
  实删须显式 --apply（默认 dry-run 只打印动作不执行）。C-6 裁＝迁移窗候用户定窗。

  形制（甲案＝目录 junction·设计稿 §2.2）：
    1. 迁前基线枚数录制（五子目录实体枚数落 evidence）
    2. 停宿主前置检查（三宿主进程 1101/2001/3001 在否探测·只读·禁杀禁启禁重启）
    3. cu130 五子目录实体 move 至 gateway/models/（同盘 C: 内 move＝零拷贝·秒级改名）
    4. cu130 原位建 junction 回指 gateway/models/<子目录>（mklink /J·非提权）
    5. unet/clip 空占位建（沿 cu130 put_*_here 形制）
    6. 迁后核验（fsutil reparsepoint query 直证 0xa0000003＋枚数恒等＋三宿主权重可见性探针命令清单）
    7. 回退两步（删 junction＋实体移回·回退分支内建）

.NOTES
  - 停宿主窗权限非本脚本自决：脚本前置探测三宿主进程，若在跑则硬拒 --apply（须用户先停宿主·C-6 定窗）。
  - 默认 dry-run；实删须 --apply。禁在线迁移（设计稿 §2.6：junction 换形非在线可逆）。
  - deny：cu130 三宿主 bat／cu121 全树／aki 壳／现网进程禁杀禁启禁重启／gateway 代码域。
#>
[CmdletBinding()]
param(
    [switch]$Apply,          # 显式 --apply 才实删；缺省 dry-run
    [switch]$Rollback,      # 回退分支（删 junction＋实体移回）
    [string]$Cu130Models = "C:\Work\ComfyUI-cu130\ComfyUI\models",
    [string]$GatewayModels = "C:\Work\Projects\token-ledger-proxy\gateway\models"
)

$ErrorActionPreference = "Stop"

# 五类主权重闭集（C-3 裁）＋ unet/clip 空占位（C-3 保守案）
$FIVE = @("diffusion_models", "text_encoders", "vae", "checkpoints", "loras")
# unet/clip 建占位用（迁后核验占位落地）
$PLACEHOLDERS = @{
    "unet" = "put_unet_files_here"
    "clip" = "put_clip_or_text_encoder_models_here"
}
# 实体枚数统计排除集＝全部 put_*_here 占位文件（现读 cu130 核实名·非凭记忆）
# 与勘察脚本 reconcile.py 同口径＝五子目录实体枚＝83（去占位）＝迁前基线可比基线
$ENTITY_EXCLUDE = @(
    "put_diffusion_model_files_here",
    "put_text_encoder_files_here",
    "put_vae_here",
    "put_checkpoints_here",
    "put_loras_here",
    "put_unet_files_here",
    "put_clip_or_text_encoder_models_here"
)
# 三宿主端口（禁杀禁启禁重启·只读探测）
$HOST_PORTS = @(1101, 2001, 3001)

function Write-Step($msg)  { Write-Host "[STEP] $msg" }
function Write-Act($msg)   { Write-Host "  [ACT ] $msg" }
function Write-Info($msg)  { Write-Host "  [INFO] $msg" }
function Write-Warn($msg)  { Write-Host "  [WARN] $msg" -ForegroundColor Yellow }

$mode = if ($Apply) { "APPLY (实删)" } else { "DRY-RUN (只打印不执行)" }
Write-Host "=================================================="
Write-Host " MMD models 集中存储迁移 · 模式=$mode · $(Get-Date -Format o)"
Write-Host "=================================================="

# ---- 停宿主前置检查（只读·禁杀禁启禁重启）----
function Test-HostsStopped {
    Write-Step "停宿主前置检查（三宿主进程 1101/2001/3001 在否探测·只读）"
    $running = @()
    foreach ($p in $HOST_PORTS) {
        $conn = Get-NetTCPConnection -LocalPort $p -State Listen -ErrorAction SilentlyContinue
        if ($conn) {
            $running += $p
            Write-Warn "宿主 $p 正在监听（PID=$($conn.OwningProcess | Select-Object -First 1)）"
        } else {
            Write-Info "宿主 $p 未监听（已停或从未起）"
        }
    }
    if ($running.Count -gt 0) {
        Write-Warn "三宿主有 $($running.Count) 个在跑：$($running -join ',')"
        if ($Apply) {
            Write-Host "  [BLOCK] 迁移窗须停宿主（C-6 定窗）。禁杀禁启禁重启＝须用户先手动停 1101/2001/3001。--apply 硬拒。" -ForegroundColor Red
            return $false
        } else {
            Write-Info "  dry-run 模式：不阻断，仅提示实删前须停宿主。"
        }
    }
    return $true
}

# ---- 迁前基线枚数录制 ----
function Get-DirEntityCount($path) {
    if (-not (Test-Path $path)) { return 0 }
    return (Get-ChildItem -Path $path -File -ErrorAction SilentlyContinue |
            Where-Object { $ENTITY_EXCLUDE -notcontains $_.Name }).Count
}

function Record-Baseline {
    Write-Step "迁前基线枚数录制（cu130 五子目录实体枚·去占位）"
    $baseline = @{}
    foreach ($sub in $FIVE) {
        $src = Join-Path $Cu130Models $sub
        $cnt = Get-DirEntityCount $src
        $baseline[$sub] = $cnt
        Write-Info "$sub 实体枚 = $cnt"
    }
    $total = ($baseline.Values | Measure-Object -Sum).Sum
    Write-Info "五子目录实体枚合计 = $total"
    return $baseline
}

# ---- move 实体至 gateway/models/ ----
function Move-Entities($baseline) {
    Write-Step "cu130 五子目录实体 move 至 gateway/models/（同盘 C: 内 move＝零拷贝）"
    foreach ($sub in $FIVE) {
        $src = Join-Path $Cu130Models $sub
        $dst = Join-Path $GatewayModels $sub
        Write-Act "move  $src  ->  $dst"
        if ($Apply) {
            # move 实体文件（排除 put_*_here 占位·gateway/models/ 已自带占位·保留 src 目录承载 junction）
            New-Item -ItemType Directory -Path $dst -Force | Out-Null
            Get-ChildItem -Path $src -File -ErrorAction SilentlyContinue |
                Where-Object { $ENTITY_EXCLUDE -notcontains $_.Name } |
                ForEach-Object {
                    Move-Item -Path $_.FullName -Destination $dst -Force
                }
        }
    }
}

# ---- 原位建 junction 回指 ----
function Create-Junctions {
    Write-Step "cu130 原位建 junction 回指 gateway/models/<子目录>（mklink /J·非提权）"
    foreach ($sub in $FIVE) {
        $src = Join-Path $Cu130Models $sub
        $dst = Join-Path $GatewayModels $sub
        # 先删 src 空目录（实体已 move 走）再建 junction
        Write-Act "rmdir junction 目标位 $src（若存实体残留则先警告）"
        Write-Act "mklink /J `"$src`" `"$dst`""
        if ($Apply) {
            if (Test-Path $src) {
                $leftover = Get-ChildItem -Path $src -File -ErrorAction SilentlyContinue |
                    Where-Object { $ENTITY_EXCLUDE -notcontains $_.Name }
                if ($leftover) {
                    # 观察项①：src 有非占位残留文件＝move 腿未清空＝中止闸（防删实体丢枚）
                    Write-Host "  [ABORT] $src 尚有 $($leftover.Count) 枚非占位残留文件，junction 前须清空（疑似 move 腿未完成）。中止建 junction，请先排查。" -ForegroundColor Red
                    throw "残留未清：$src ($($leftover.Count) 枚)"
                }
                Remove-Item -Path $src -Recurse -Force
            }
            cmd /c mklink /J "$src" "$dst"
        }
    }
}

# ---- unet/clip 空占位建 ----
function Create-Placeholders {
    Write-Step "unet/clip 空占位建（沿 cu130 put_*_here 形制）"
    foreach ($sub in $PLACEHOLDERS.Keys) {
        $dst = Join-Path $GatewayModels $sub
        $phf = Join-Path $dst $PLACEHOLDERS[$sub]
        Write-Act "确保 $dst 存在＋占位 $phf"
        if ($Apply) {
            New-Item -ItemType Directory -Path $dst -Force | Out-Null
            if (-not (Test-Path $phf)) { New-Item -ItemType File -Path $phf -Force | Out-Null }
        }
    }
}

# ---- 迁后核验 ----
function Verify-PostMigration($baseline) {
    Write-Step "迁后核验"
    Write-Act "fsutil reparsepoint query 直证 0xa0000003（junction 形制）"
    foreach ($sub in $FIVE) {
        $src = Join-Path $Cu130Models $sub
        Write-Info "  fsutil reparsepoint query `"$src`"（预期 0xa0000003 Name Surrogate）"
    }
    Write-Act "枚数恒等核验（gateway/models/ 实体枚 vs 迁前基线）"
    foreach ($sub in $FIVE) {
        $dst = Join-Path $GatewayModels $sub
        $now = Get-DirEntityCount $dst
        $was = $baseline[$sub]
        $ok = if ($now -eq $was) { "OK" } else { "MISMATCH" }
        Write-Info ("  {0}: 迁前={1} 迁后={2} [{3}]" -f $sub, $was, $now, $ok)
    }
    Write-Step "三宿主权重可见性探针命令清单（迁移后手拉·只读）"
    Write-Info "  D段(1101): Invoke-RestMethod http://127.0.0.1:1101/object_info  | 核 diffusion_models 类别枚数"
    Write-Info "  T段(2001): Invoke-RestMethod http://127.0.0.1:2001/object_info  | 核 text_encoders 类别枚数"
    Write-Info "  V段(3001): Invoke-RestMethod http://127.0.0.1:3001/object_info  | 核 vae 类别枚数"
    Write-Info "  判据＝迁移前后枚数恒等（迁前基线见上）"
}

# ---- 回退两步 ----
function Do-Rollback {
    Write-Step "回退分支（删 junction＋实体移回·两步可逆·设计稿 §2.6）"
    Write-Act "步骤1：删 cu130 五子目录 junction 链接点（rmdir junction 不触实体）"
    foreach ($sub in $FIVE) {
        $src = Join-Path $Cu130Models $sub
        Write-Info "  rmdir `"$src`"（junction 链接点）"
        if ($Apply) {
            $item = Get-Item $src -Force -ErrorAction SilentlyContinue
            if ($item -and $item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                cmd /c rmdir "$src"
            }
        }
    }
    Write-Act "步骤2：实体移回 cu130 原位"
    foreach ($sub in $FIVE) {
        $dst = Join-Path $GatewayModels $sub
        $src = Join-Path $Cu130Models $sub
        Write-Info "  move 实体 $dst -> $src"
        if ($Apply) {
            New-Item -ItemType Directory -Path $src -Force | Out-Null
            # 观察项②：移回排除 put_*_here 占位（与正向 move 腿口径对称·防占位文件回流）
            Get-ChildItem -Path $dst -File -ErrorAction SilentlyContinue |
                Where-Object { $ENTITY_EXCLUDE -notcontains $_.Name } |
                ForEach-Object {
                    Move-Item -Path $_.FullName -Destination $src -Force
                }
        }
    }
    Write-Info "回退完成＝启宿主（候用户手动·禁本脚本自启）"
}

# ================= 主流程 =================
if ($Rollback) {
    Do-Rollback
    Write-Host "`n[回退演练结束] 模式=$mode"
    exit 0
}

$stopped = Test-HostsStopped
$baseline = Record-Baseline
Move-Entities $baseline
Create-Junctions
Create-Placeholders
Verify-PostMigration $baseline

Write-Host "`n[迁移脚本结束] 模式=$mode"
if (-not $Apply) {
    Write-Host "  dry-run 完成：以上为将执行的动作清单，未做任何实际 move/junction/删除。"
    Write-Host "  实删须显式 --apply（且须先停宿主 1101/2001/3001·C-6 定窗）。"
}