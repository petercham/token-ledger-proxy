#!/usr/bin/env python3
"""B 区挂点注册内核件（TK-UNIGW-HOOK-20261213-1 S-1）.

终态一句话＝挂点注册/调用/fail-soft 三原语＋HOOK_IDS 闭集真源（码面＝唯一
真源，守卫册 T6 两面漂移钉＝单真源防三源沿 OBS T3 先例）。本票只定义挂点位
与 fail-soft，不搬家任何语义：两语义族实现体全部留在调用方内核原位（语义
搬挂点后归插件重构刀另行开票＝票 §④ 白纸）。

三原语（票 §②S-1）：
  HOOK_IDS     挂点闭集枚举真源＝终裁 H-1 甲在册（DECISIONS
               DEC-HOST-20261213-HOOK4-ADJ）＝四枚＝B4 三纯函数各一对位
               ＋B2 快照供值一枚；乙（粗粒度并语义族）驳回登记。
  register_hook(hook_id, fn, source)
               闭集形状查（只查挂点号在场，不查语义＝K-6「禁查语义词表」
               两立律镜像）；hook_id ∉ HOOK_IDS＝drop＋一行归因永不 raise；
               fn 不可调用＝同款 drop；source＝注册来源字符串（归因用＝
               载体①白纸见下）。
  get_hook(hook_id)
               缺位返回 None；返回值 None 是唯一缺位语义（随修注① 效力面值
               白纸＝「挂点返回值在场（含假值）即终值；仅 None＝缺位/异常→
               内核默认路径」＝问讯形制 `or` 回退禁用、判缺一律 `is None`）。
  clear_hooks()
               测试复位腿。

调用纪律（票 §②S-1.3＋随修注①＝S-3 守卫钉）：get_hook 只允许缺位回落内核
默认；挂点实现体抛任何异常＝调用侧 try/except 吞一行归因→内核默认
（fail-soft＝F-4 族滚用）；挂点问讯＝单 dict 查表，缺位时零额外开销。

注册来源闸（票 §②S-1.4＝候裁附段终裁载体①在册）＝注册原语只接受内核族
显式调用＝本票无声明式申报载体（提供方上线＝申报载体随插件重构刀三处一体
届时另票＝载体②归另票登记/载体③YAGNI 驳回）。source 字段＝内核族调用方
自述＝只作归因，不作准入判定（准入＝拓扑：本件只被内核族 import）。

红线（架构书 §七＝plugin_registry 同款自述在册）＝本件永不 import 主链件
／永不 import 任何插件代码＝import 面＝stdlib ∪ {plugin_registry}（本票
无申报读面＝plugin_registry 实际零 import＝面内允许≠必 import）。域语义
词零入本件＝本件只持挂点号与归因文案，不持任何业务词汇（词表纯度＝守卫册
T7 钉＝与 K-6 禁查词表两立律镜像）。
"""
from __future__ import annotations

# 挂点闭集枚举真源（票 §②S-1.1＝终裁 H-1 甲转正即终值）.
# 四枚＝B4 三调用面对位三枚（absorb_plan 计划解析／absorb_rewrite 改写
# 对位／absorb_synth_message 合成文案对位）＋B2 快照供值一枚
# （engine_live_provider）.
# 排队闸（§四-1 YAGNI 只登记）／usage 解析（§四-3 射程外）／chat 转发面
# （§四 总判词留内核）／业务门（契约 §二 流量挂点归路由门禁票）＝四枚均
# 不列值＝点名勿呈.
HOOK_IDS = frozenset((
    "absorb_plan",
    "absorb_rewrite",
    "absorb_synth_message",
    "engine_live_provider",
))

_HOOKS = {}                   # {hook_id: fn}＝单 dict 查表＝缺位零额外开销


def _attribute(msg):
    """一行归因（状态变更才一行＝沿 REG/OBS 归因不刷屏口径）；永不 raise。"""
    print("[hook-registry] %s" % msg, flush=True)


def register_hook(hook_id, fn, source):
    """挂点注册原语（票 §②S-1.2）→ bool（在岗/被拒）；永不 raise.

    闭集形状查＝只查挂点号 ∈ HOOK_IDS（在场＝形状），永不查挂点语义
    （K-6 两立律镜像）；∉ 闭集＝drop＋一行归因；fn 不可调用＝同款 drop；
    重复注册＝整体重绑（后到替换＋一行归因＝测试与提供方换形的确定性语义，
    字典单键赋值 GIL 原子＝沿 OBS 容器无锁重绑口径）。
    source＝内核族调用方自述字符串（载体①＝只作归因不作准入判定；准入靠
    import 拓扑＝本件只被内核族 import＝红线守卫册 T5 钉）。
    """
    try:
        if hook_id not in HOOK_IDS:
            _attribute("register %r outside HOOK_IDS closed set -> dropped "
                       "(source=%r)" % (hook_id, source))
            return False
        if not callable(fn):
            _attribute("register %r: %r is not callable -> dropped "
                       "(source=%r)" % (hook_id, fn, source))
            return False
        if hook_id in _HOOKS:
            _attribute("hook %r re-registered by source=%r -> replacing the "
                       "previous implementation" % (hook_id, source))
        _HOOKS[hook_id] = fn
        return True
    except Exception:                 # 注册面永不 raise（fail-soft＝F-4 族）
        _attribute("register failed for %r -> dropped (never raises)" % (hook_id,))
        return False


def get_hook(hook_id):
    """挂点读取原语（票 §②S-1.2＋随修注①）→ fn 或 None；永不 raise.

    缺位返回 None＝None 是唯一缺位语义；返回值在场（含假值）即终值＝调用侧
    判缺一律 `is None`、`or` 回退禁用（四枚返回域不可预设＝回读语义写死非
    重合）。挂点实现体自身异常不经本件＝调用侧问讯腿 try/except 兜。
    """
    try:
        return _HOOKS.get(hook_id)
    except Exception:                 # 理论不可达；永不 raise＝缺位语义
        return None


def clear_hooks():
    """测试复位腿（票 §②S-1.2）＝清空注册表；永不 raise。"""
    try:
        _HOOKS.clear()
    except Exception:
        pass
