/* 글자수 상자 – 바이트 계산기 */
(function () {
  "use strict";
  var T = window.TextBox;
  var $ = T.$;

  var input = $("#byteInput");
  if (!input) return;

  var PRESETS = [
    { key: "seoteuk", label: "세특 1,500B", limit: 1500 },
    { key: "haengteuk", label: "행특 1,500B", limit: 1500 },
    { key: "jinro", label: "진로활동 2,100B", limit: 2100 },
    { key: "jayul", label: "자율활동 1,500B", limit: 1500 },
    { key: "dongari", label: "동아리 1,500B", limit: 1500 },
    { key: "resume800", label: "자소서 800B", limit: 800 },
    { key: "resume1000", label: "자소서 1,000B", limit: 1000 }
  ];
  var STORE_TEXT = "textbox.byte.text.v1";
  var STORE_LIMIT = "textbox.byte.limit.v1";
  var STORE_NAME = "textbox.byte.name.v1";

  var limitInput = $("#limitInput");
  var nameInput = $("#limitName");
  var gaugeFill = $("#byteGaugeFill");
  var gaugeLine = $("#byteGaugeText");
  var out = {
    utf8: $("#byteUtf8"),
    euc: $("#byteEuc"),
    left: $("#byteLeft"),
    chars: $("#byteChars"),
    noSpace: $("#byteNoSpace"),
    lines: $("#byteLines"),
    over: $("#byteOver")
  };
  var copyBtn = $("#byteCopy");
  var clearBtn = $("#byteClear");
  var saveState = $("#byteSaveState");
  var timer = null;

  function currentPreset() {
    var limit = parseInt(limitInput.value, 10);
    for (var i = 0; i < PRESETS.length; i++) {
      if (PRESETS[i].limit === limit && nameInput.value.trim() === PRESETS[i].label.replace(/ [\d,]+B$/, "")) {
        return PRESETS[i].key;
      }
    }
    return "";
  }

  function render() {
    var text = input.value;
    var utf8 = T.countBytesUtf8(text);
    var euc = T.countBytesEucKr(text);
    var limit = parseInt(limitInput.value, 10);
    var hasLimit = limitInput.value !== "" && !isNaN(limit) && limit > 0;

    out.utf8.innerHTML = T.fmtNumber(utf8) + "<small>B</small>";
    out.euc.innerHTML = T.fmtNumber(euc) + "<small>B</small>";
    out.chars.innerHTML = T.fmtNumber(T.cpLength(text)) + "<small>자</small>";
    out.noSpace.innerHTML = T.fmtNumber(T.countChars(text)) + "<small>자</small>";
    out.lines.innerHTML = T.fmtNumber(T.countLines(text)) + "<small>줄</small>";

    if (hasLimit) {
      var left = limit - utf8;
      var pct = (utf8 / limit) * 100;
      gaugeFill.style.width = Math.min(pct, 100) + "%";
      gaugeFill.classList.toggle("is-over", left < 0);
      out.left.innerHTML = (left < 0 ? "−" : "") + T.fmtNumber(Math.abs(left)) + " " + (left < 0 ? "<small>B 초과</small>" : "<small>B 남음</small>");
      out.left.classList.toggle("is-over", left < 0);
      gaugeLine.innerHTML = "기준 <strong>" + T.fmtNumber(limit) + "B</strong> · 현재 <strong>" +
        T.fmtNumber(utf8) + "B</strong> (" + Math.round(pct) + "%)";
      if (out.over) {
        out.over.hidden = left >= 0;
        out.over.textContent = left < 0
          ? "기준보다 " + T.fmtNumber(-left) + "B 넘었어요. " + T.fmtNumber(T.cpLength(text)) + "자에서 줄여야 해요."
          : "";
      }
    } else {
      gaugeFill.style.width = "0%";
      gaugeFill.classList.remove("is-over");
      out.left.innerHTML = "–";
      out.left.classList.remove("is-over");
      gaugeLine.textContent = "기준 바이트를 넣으면 남은 양이 보여요.";
      if (out.over) out.over.hidden = true;
    }
  }

  function saveSoon() {
    if (saveState) {
      saveState.classList.remove("is-saved");
      saveState.querySelector(".txt").textContent = "입력 중…";
    }
    window.clearTimeout(timer);
    timer = window.setTimeout(function () {
      try {
        localStorage.setItem(STORE_TEXT, input.value);
        localStorage.setItem(STORE_LIMIT, limitInput.value);
        localStorage.setItem(STORE_NAME, nameInput.value);
        if (saveState) {
          saveState.classList.add("is-saved");
          saveState.querySelector(".txt").textContent = "자동 저장됨";
        }
      } catch (e) { /* 무시 */ }
    }, 400);
  }

  try {
    var sText = localStorage.getItem(STORE_TEXT);
    var sLimit = localStorage.getItem(STORE_LIMIT);
    var sName = localStorage.getItem(STORE_NAME);
    if (sText) input.value = sText;
    if (sLimit) limitInput.value = sLimit;
    if (sName) nameInput.value = sName;
    if (sText && saveState) {
      saveState.classList.add("is-saved");
      saveState.querySelector(".txt").textContent = "자동 저장됨";
    }
  } catch (e) { /* 무시 */ }

  T.$$(".preset-chip").forEach(function (chip) {
    var limit = chip.getAttribute("data-limit");
    var name = chip.getAttribute("data-name");
    if (limit === limitInput.value && name === nameInput.value) chip.classList.add("is-on");
    chip.addEventListener("click", function () {
      limitInput.value = limit;
      nameInput.value = name;
      T.$$(".preset-chip").forEach(function (c) { c.classList.toggle("is-on", c === chip); });
      render();
      saveSoon();
    });
  });

  input.addEventListener("input", function () { render(); saveSoon(); });
  limitInput.addEventListener("input", function () {
    T.$$(".preset-chip").forEach(function (c) {
      c.classList.toggle("is-on", c.getAttribute("data-limit") === limitInput.value);
    });
    render();
    saveSoon();
  });
  nameInput.addEventListener("input", saveSoon);

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      if (!input.value) return T.flashButton(copyBtn, "복사할 글 없음");
      T.copyText(input.value).then(function () {
        T.flashButton(copyBtn, "✓ 복사했어요");
      });
    });
  }
  if (clearBtn) {
    clearBtn.addEventListener("click", function () {
      input.value = "";
      try { localStorage.removeItem(STORE_TEXT); } catch (e) { /* 무시 */ }
      render();
      input.focus();
    });
  }

  render();
})();
