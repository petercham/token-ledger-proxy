// rev-SWITCHCTRL（TK-UNIGW-SWITCHCTRL-20261217-1）＝管控页最小逻辑：
// split-switch 控制卡＝当前读数回显（BOOT 装载注入＋提交回显更新）→二次确认
// 弹窗→POST /comfy/admin/split-switch（带 key＝写面在 key 闸内）→回显更新→
// 直投基线模（False）开启态常驻警示条。两面分治白纸＝本页零触碰 /monitor 面；
// 数据读取走既有 GET 面＋POST 带 key（凭据载体沿监视页现制＝localStorage
// "strata.apikey" 只读同款键名＝monitor 文件零改动）。
(function () {
  "use strict";

  var stateEl = document.getElementById("state");
  var toggleBtn = document.getElementById("toggle");
  var warnbar = document.getElementById("warnbar");
  var msgEl = document.getElementById("msg");
  var keyEl = document.getElementById("key");
  var saveBtn = document.getElementById("savekey");
  var checkBtn = document.getElementById("checkkey");
  var keyMsg = document.getElementById("keymsg");

  var current = !!(BOOT && BOOT.split_switch);

  function render() {
    stateEl.textContent = current ? "分段模（True）" : "直投基线模（False）";
    stateEl.className = "state " + (current ? "on" : "off");
    toggleBtn.textContent = current ? "切换为直投基线模" : "切换为分段模";
    warnbar.classList.toggle("show", !current);
  }

  function apiKey() {
    try {
      var v = localStorage.getItem("strata.apikey");
      return v === null ? "" : JSON.parse(v);
    } catch (e) { return ""; }
  }

  (function initKey() {
    var k = apiKey();
    if (k) keyEl.value = k;
    saveBtn.addEventListener("click", function () {
      var v = keyEl.value.trim();
      try { localStorage.setItem("strata.apikey", JSON.stringify(v)); } catch (e) {}
      keyMsg.textContent = v ? "已保存，只存在这台浏览器里" : "已清空";
      keyMsg.className = "msg ok";
    });
    // rev-AGGKEY（AGGKEY-20261221 案二最小落地）＝key 卡『校验』按钮：带当前
    // 输入 key 请求现成轻量读面 GET /comfy/ports（零新增端点）＝200 且 JSON
    // 对象→「key 有效」；401→「key 不在插件面册内」。校验结果只回显状态
    // 文本零裸 key 回显；校验通过态不阻断保存（用户自决＝保存行为零变）。
    checkBtn.addEventListener("click", function () {
      var v = keyEl.value.trim();
      if (!v) {
        keyMsg.textContent = "请先输入 key 再校验";
        keyMsg.className = "msg err";
        return;
      }
      checkBtn.disabled = true;
      keyMsg.textContent = "校验中…";
      keyMsg.className = "msg";
      fetch("/comfy/ports", {
        cache: "no-store",
        headers: { "Authorization": "Bearer " + v }
      }).then(function (r) {
        if (r.status === 401) {
          keyMsg.textContent = "key 不在插件面册内";
          keyMsg.className = "msg err";
          return null;
        }
        return r.json().then(function (j) {
          if (r.status === 200 && j && typeof j === "object"
              && !Array.isArray(j)) {
            keyMsg.textContent = "key 有效";
            keyMsg.className = "msg ok";
          } else {
            keyMsg.textContent = "校验失败：HTTP " + r.status;
            keyMsg.className = "msg err";
          }
        }).catch(function () {
          keyMsg.textContent = "校验失败：响应非 JSON";
          keyMsg.className = "msg err";
        });
      }).catch(function (e) {
        keyMsg.textContent = "校验失败：网络错误 " + e;
        keyMsg.className = "msg err";
      }).finally(function () {
        checkBtn.disabled = false;
      });
    });
  })();

  function setMsg(text, cls) {
    msgEl.textContent = text;
    msgEl.className = "msg " + (cls || "");
  }

  toggleBtn.addEventListener("click", function () {
    var target = !current;
    var words = target
      ? "分段模＝按分段调度重编译成三段投送。确认开启？"
      : "直投基线模＝整图直投 D 段宿主、能力闸旁路（串行基线）。确认切换？";
    if (!window.confirm(words)) return;      // 二次确认（条目35 白纸）
    toggleBtn.disabled = true;
    setMsg("提交中…", "");
    var headers = { "Content-Type": "application/json" };
    var k = apiKey();
    if (k) headers["Authorization"] = "Bearer " + k;
    fetch("/comfy/admin/split-switch", {
      method: "POST",
      headers: headers,
      body: JSON.stringify({ value: target }),
      cache: "no-store"
    }).then(function (r) {
      return r.text().then(function (t) {
        var j = null;
        try { j = JSON.parse(t); } catch (e) {}
        if (r.status === 401) {
          setMsg("401：key 缺失或不在册（与提交面同闸）。", "err");
          return;
        }
        if (r.status === 200 && j && j.ok) {
          current = !!j.value;
          render();
          setMsg("已切换为" + (current ? "分段模" : "直投基线模")
                 + "，" + (j.effective_by_s || 5) + "s 内提交面行为随模生效"
                 + "（零重启）。", "ok");
          return;
        }
        var code = j && j.error && j.error.code ? j.error.code : ("HTTP " + r.status);
        setMsg("切换失败：" + code, "err");
      });
    }).catch(function (e) {
      setMsg("切换失败：网络错误 " + e, "err");
    }).finally(function () {
      toggleBtn.disabled = false;
    });
  });

  render();
})();
