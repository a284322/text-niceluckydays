/* 글자수 상자 – 공통 도우미 + 홈(글자수 세기) */
(function () {
  "use strict";

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* ---------- 계산 도우미 (다른 페이지에서도 사용) ---------- */
  function cpLength(text) { return Array.prototype.slice.call(text).length; }

  function countChars(text) {
    return cpLength(text.replace(/\s/g, ""));
  }

  function countBytesEucKr(text) {
    var n = 0;
    var chars = Array.prototype.slice.call(text);
    for (var i = 0; i < chars.length; i++) {
      var c = chars[i].codePointAt(0);
      if (c <= 0x7f) n += 1;
      else if (c > 0xffff) n += 3;
      else n += 2;
    }
    return n;
  }

  function countBytesUtf8(text) {
    if (window.TextEncoder) return new TextEncoder().encode(text).length;
    return unescape(encodeURIComponent(text)).length;
  }

  function countWords(text) {
    var t = text.trim();
    if (!t) return 0;
    return t.split(/\s+/).length;
  }

  function countLines(text) {
    if (!text) return 0;
    return text.split("\n").length;
  }

  function fmtDuration(sec) {
    sec = Math.max(0, Math.round(sec));
    if (sec < 60) return sec + "초";
    var m = Math.floor(sec / 60);
    var s = sec % 60;
    return s ? m + "분 " + s + "초" : m + "분";
  }

  function fmtNumber(n) {
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.top = "-1000px";
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand("copy") ? resolve() : reject(new Error("copy failed"));
      } catch (e) {
        reject(e);
      } finally {
        document.body.removeChild(ta);
      }
    });
  }

  function flashButton(btn, msg) {
    if (!btn) return;
    var original = btn.getAttribute("data-label") || btn.textContent;
    btn.setAttribute("data-label", original);
    btn.textContent = msg;
    btn.disabled = true;
    window.setTimeout(function () {
      btn.textContent = original;
      btn.disabled = false;
    }, 1400);
  }

  window.TextBox = {
    cpLength: cpLength,
    countChars: countChars,
    countBytesEucKr: countBytesEucKr,
    countBytesUtf8: countBytesUtf8,
    countWords: countWords,
    countLines: countLines,
    fmtDuration: fmtDuration,
    fmtNumber: fmtNumber,
    copyText: copyText,
    flashButton: flashButton,
    $: $,
    $$: $$
  };

  /* ---------- 홈: 글자수 세기 ---------- */
  var input = $("#textInput");
  if (!input) return;

  var STORE_TEXT = "textbox.text.v1";
  var STORE_GOAL = "textbox.goal.v1";
  var out = {
    withSpace: $("#statWithSpace"),
    noSpace: $("#statNoSpace"),
    words: $("#statWords"),
    lines: $("#statLines"),
    byteEuc: $("#statByteEuc"),
    byteUtf8: $("#statByteUtf8"),
    manuscript: $("#statManuscript"),
    read: $("#statRead"),
    speak: $("#statSpeak")
  };
  var goalInput = $("#goalInput");
  var gaugeFill = $("#gaugeFill");
  var gaugeText = $("#gaugeText");
  var gaugeLeft = $("#gaugeLeft");
  var saveState = $("#saveState");
  var copyBtn = $("#copyBtn");
  var clearBtn = $("#clearBtn");
  var saveTimer = null;

  function setText(el, value, suffix) {
    if (!el) return;
    el.innerHTML = "";
    el.appendChild(document.createTextNode(value));
    if (suffix) {
      var small = document.createElement("small");
      small.textContent = suffix;
      el.appendChild(small);
    }
  }

  function renderGoal(withSpace) {
    var goal = parseInt(goalInput.value, 10);
    if (!goalInput.value || isNaN(goal) || goal <= 0) {
      gaugeFill.style.width = "0%";
      gaugeFill.classList.remove("is-over");
      gaugeText.textContent = "목표 글자수를 넣으면 진행률이 보여요.";
      gaugeLeft.textContent = "";
      return;
    }
    var pct = (withSpace / goal) * 100;
    gaugeFill.style.width = Math.min(pct, 100) + "%";
    gaugeFill.classList.toggle("is-over", withSpace > goal);
    gaugeText.innerHTML = "목표 <strong>" + fmtNumber(goal) + "자</strong> 중 <strong>" +
      fmtNumber(withSpace) + "자</strong> (" + Math.round(pct) + "%)";
    if (withSpace > goal) {
      gaugeLeft.innerHTML = '<span class="is-over">' + fmtNumber(withSpace - goal) + "자 넘었어요</span>";
    } else {
      gaugeLeft.innerHTML = "남은 글자 <strong>" + fmtNumber(goal - withSpace) + "자</strong>";
    }
  }

  function render() {
    var text = input.value;
    var withSpace = cpLength(text);
    var noSpace = countChars(text);
    var euc = countBytesEucKr(text);
    var utf8 = countBytesUtf8(text);
    var manuscript = withSpace / 200;
    var manuscriptUp = Math.ceil(manuscript);

    setText(out.withSpace, fmtNumber(withSpace), "자");
    setText(out.noSpace, fmtNumber(noSpace), "자");
    setText(out.words, fmtNumber(countWords(text)), "개");
    setText(out.lines, fmtNumber(countLines(text)), "줄");
    setText(out.byteEuc, fmtNumber(euc), "B");
    setText(out.byteUtf8, fmtNumber(utf8), "B");
    if (out.manuscript) {
      out.manuscript.innerHTML = "";
      out.manuscript.appendChild(document.createTextNode(manuscript ? manuscript.toFixed(1) : "0.0"));
      var small = document.createElement("small");
      small.textContent = "매 · " + manuscriptUp + "장";
      out.manuscript.appendChild(small);
    }
    setText(out.read, fmtDuration((withSpace / 500) * 60));
    setText(out.speak, fmtDuration((withSpace / 350) * 60));
    renderGoal(withSpace);
  }

  function markSaved() {
    if (!saveState) return;
    saveState.classList.add("is-saved");
    saveState.querySelector(".txt").textContent = "자동 저장됨";
  }

  function markTyping() {
    if (!saveState) return;
    saveState.classList.remove("is-saved");
    saveState.querySelector(".txt").textContent = "입력 중…";
  }

  function saveSoon() {
    markTyping();
    window.clearTimeout(saveTimer);
    saveTimer = window.setTimeout(function () {
      try {
        localStorage.setItem(STORE_TEXT, input.value);
        if (goalInput.value + "") localStorage.setItem(STORE_GOAL, goalInput.value);
        markSaved();
      } catch (e) { /* 저장 공간이 없어도 계산은 계속 */ }
    }, 400);
  }

  /* 처음 열 때 임시저장 복원 */
  try {
    var savedText = localStorage.getItem(STORE_TEXT);
    var savedGoal = localStorage.getItem(STORE_GOAL);
    if (savedText) {
      input.value = savedText;
      markSaved();
    }
    if (savedGoal) goalInput.value = savedGoal;
  } catch (e) { /* 무시 */ }

  input.addEventListener("input", function () {
    render();
    saveSoon();
  });

  if (goalInput) {
    goalInput.addEventListener("input", function () {
      render();
      $$(".goal-presets .chip").forEach(function (chip) {
        chip.classList.toggle("is-on", chip.getAttribute("data-goal") === goalInput.value);
      });
      saveSoon();
    });
    $$(".goal-presets .chip").forEach(function (chip) {
      chip.addEventListener("click", function () {
        goalInput.value = chip.getAttribute("data-goal");
        $$(".goal-presets .chip").forEach(function (c) {
          c.classList.toggle("is-on", c === chip);
        });
        render();
        saveSoon();
      });
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      if (!input.value) {
        flashButton(copyBtn, "복사할 글 없음");
        return;
      }
      copyText(input.value).then(function () {
        flashButton(copyBtn, "✓ 복사했어요");
      }).catch(function () {
        input.select();
        flashButton(copyBtn, "Ctrl+C로 복사");
      });
    });
  }

  if (clearBtn) {
    clearBtn.addEventListener("click", function () {
      input.value = "";
      try {
        localStorage.removeItem(STORE_TEXT);
      } catch (e) { /* 무시 */ }
      render();
      markTyping();
      input.focus();
    });
  }

  render();
})();
