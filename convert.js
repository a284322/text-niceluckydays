/* 글자수 상자 – 텍스트 변환기 */
(function () {
  "use strict";
  var T = window.TextBox;
  var $ = T.$;

  var input = $("#cvInput");
  if (!input) return;

  var STORE = "textbox.convert.text.v1";
  var outBox = $("#cvOut");
  var sum = $("#cvSummary");
  var copyBtn = $("#cvCopy");
  var useBtn = $("#cvUse");
  var clearBtn = $("#cvClear");
  var saveState = $("#cvSaveState");
  var timer = null;

  var opts = {
    stripHtml: $("#optStripHtml"),
    trimAll: $("#optTrimAll"),
    collapseSpaces: $("#optCollapseSpaces"),
    trimLines: $("#optTrimLines"),
    dropEmpty: $("#optDropEmpty"),
    collapseBlank: $("#optCollapseBlank"),
    dedupe: $("#optDedupe"),
    newlineToComma: $("#optNlComma"),
    commaToNewline: $("#optCommaNl"),
    numbering: $("#optNumbering")
  };

  function caseMode() {
    var checked = document.querySelector('input[name="cvCase"]:checked');
    return checked ? checked.value : "none";
  }

  function transform(raw) {
    var s = raw;
    if (opts.stripHtml && opts.stripHtml.checked) {
      s = s.replace(/<script[\s\S]*?<\/script>/gi, "").replace(/<style[\s\S]*?<\/style>/gi, "");
      s = s.replace(/<br\s*\/?>/gi, "\n").replace(/<\/(p|div|li|h[1-6]|tr)>/gi, "\n");
      s = s.replace(/<[^>]+>/g, "");
      s = s.replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"');
    }
    if (opts.trimAll && opts.trimAll.checked) s = s.trim();
    if (opts.collapseSpaces && opts.collapseSpaces.checked) s = s.replace(/[ \t\u00a0]{2,}/g, " ");
    if (opts.trimLines && opts.trimLines.checked) {
      s = s.split("\n").map(function (l) { return l.replace(/[ \t]+$/g, "").replace(/^[ \t]+/g, ""); }).join("\n");
    }
    if (opts.dropEmpty && opts.dropEmpty.checked) {
      s = s.split("\n").filter(function (l) { return l.trim() !== ""; }).join("\n");
    } else if (opts.collapseBlank && opts.collapseBlank.checked) {
      s = s.replace(/\n{3,}/g, "\n\n");
    }
    if (opts.dedupe && opts.dedupe.checked) {
      var seen = {};
      s = s.split("\n").filter(function (l) {
        var key = l.trim();
        if (!key) return true;
        if (seen[key]) return false;
        seen[key] = true;
        return true;
      }).join("\n");
    }
    if (opts.newlineToComma && opts.newlineToComma.checked) {
      s = s.replace(/[ \t]*\n+[ \t]*/g, ", ");
    }
    if (opts.commaToNewline && opts.commaToNewline.checked) {
      s = s.replace(/[,、]\s*/g, "\n");
    }
    var mode = caseMode();
    if (mode === "upper") s = s.toUpperCase();
    else if (mode === "lower") s = s.toLowerCase();
    else if (mode === "capital") s = s.replace(/(^|\n)([a-z])/g, function (m, p, c) { return p + c.toUpperCase(); });
    if (opts.numbering && opts.numbering.checked) {
      var n = 1;
      s = s.split("\n").map(function (l) {
        if (l.trim() === "") return l;
        return (n++) + ". " + l;
      }).join("\n");
    }
    return s;
  }

  function render() {
    document.dispatchEvent(new Event("nld:clear"));
    var result = input.value ? transform(input.value) : "";
    if (outBox) outBox.textContent = result;

    var lines = T.countLines(result);
    if (sum) {
      sum.innerHTML = "결과 <strong>" + T.fmtNumber(T.cpLength(result)) + "자</strong> · " +
        T.fmtNumber(T.countBytesUtf8(result)) + "B · " + T.fmtNumber(lines) + "줄" +
        (input.value && result ? " · 원본에서 " + T.fmtNumber(Math.max(0, T.cpLength(input.value) - T.cpLength(result))) + "자 줄었어요" : "");
    }
    return result;
  }

  function saveSoon() {
    if (saveState) {
      saveState.classList.remove("is-saved");
      saveState.querySelector(".txt").textContent = "입력 중…";
    }
    window.clearTimeout(timer);
    timer = window.setTimeout(function () {
      try {
        localStorage.setItem(STORE, input.value);
        if (saveState) {
          saveState.classList.add("is-saved");
          saveState.querySelector(".txt").textContent = "자동 저장됨";
        }
      } catch (e) { /* 무시 */ }
    }, 400);
  }

  try {
    var saved = localStorage.getItem(STORE);
    if (saved) {
      input.value = saved;
      if (saveState) {
        saveState.classList.add("is-saved");
        saveState.querySelector(".txt").textContent = "자동 저장됨";
      }
    }
  } catch (e) { /* 무시 */ }

  input.addEventListener("input", function () { render(); saveSoon(); });
  T.$$("input[type=checkbox], input[name=cvCase]").forEach(function (el) {
    el.addEventListener("change", function () { render(); });
  });

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var result = render();
      if (!result) return T.flashButton(copyBtn, "복사할 결과 없음");
      T.copyText(result).then(function () { T.flashButton(copyBtn, "✓ 복사했어요");
        if (outBox && outBox.textContent === result) document.dispatchEvent(new Event("nld:copied")); });
    });
  }
  if (useBtn) {
    useBtn.addEventListener("click", function () {
      var result = render();
      if (!result) return;
      input.value = result;
      render();
      saveSoon();
      T.flashButton(useBtn, "✓ 결과를 입력으로");
    });
  }
  if (clearBtn) {
    clearBtn.addEventListener("click", function () {
      input.value = "";
      try { localStorage.removeItem(STORE); } catch (e) { /* 무시 */ }
      render();
      input.focus();
    });
  }

  render();
})();
