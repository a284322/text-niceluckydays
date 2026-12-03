/* 글자수 상자 – 인스타·스레드 줄바꿈 변환기 */
(function () {
  "use strict";
  var T = window.TextBox;
  var $ = T.$;
  var BLANK = "\u2800"; /* 점자 빈칸: 화면에는 공백처럼 보이지만 글자로 인식된다 */

  var input = $("#igInput");
  if (!input) return;

  var STORE = "textbox.ig.text.v1";
  var preview = $("#igPreview");
  var blankCount = $("#igBlankCount");
  var charCount = $("#igChar");
  var tagCount = $("#igTags");
  var tagList = $("#igTagList");
  var copyBtn = $("#igCopy");
  var copyRawBtn = $("#igCopyRaw");
  var clearBtn = $("#igClear");
  var saveState = $("#igSaveState");
  var timer = null;

  function convert(text) {
    if (!text) return { text: "", blanks: 0 };
    var lines = text.split("\n");
    var blanks = 0;
    var outLines = lines.map(function (line) {
      if (line.trim() === "") {
        blanks += 1;
        return BLANK;
      }
      return line;
    });
    return { text: outLines.join("\n"), blanks: blanks };
  }

  function render() {
    var raw = input.value;
    var conv = convert(raw);
    var chars = T.cpLength(raw);
    var tags = raw.match(/#[^\s#]+/g) || [];

    if (blankCount) {
      if (!raw) blankCount.textContent = "빈 줄은 자동으로 점자 공백으로 바뀝니다";
      else if (conv.blanks) blankCount.textContent = "빈 줄 " + conv.blanks + "개를 점자 공백으로 바꿨어요";
      else blankCount.textContent = "빈 줄이 없어서 그대로 써도 돼요";
    }
    if (charCount) {
      charCount.innerHTML = T.fmtNumber(chars) + " / 2,200자";
      charCount.classList.toggle("is-over", chars > 2200);
    }
    if (tagCount) {
      tagCount.textContent = tags.length + " / 30개";
      tagCount.classList.toggle("is-over", tags.length > 30);
    }
    if (tagList) {
      tagList.innerHTML = "";
      tags.slice(0, 40).forEach(function (tag) {
        var span = document.createElement("span");
        span.className = "tag";
        span.textContent = tag;
        tagList.appendChild(span);
      });
    }
    if (preview) {
      preview.innerHTML = "";
      if (!raw) {
        var ph = document.createElement("span");
        ph.className = "ph";
        ph.textContent = "왼쪽에 글을 붙여넣으면 변환된 모습이 여기에 보여요.";
        preview.appendChild(ph);
      } else {
        conv.text.split("\n").forEach(function (line, i, arr) {
          if (line === BLANK) {
            var b = document.createElement("span");
            b.className = "blank-space";
            b.textContent = BLANK;
            b.title = "점자 공백(U+2800)";
            preview.appendChild(b);
          } else {
            preview.appendChild(document.createTextNode(line));
          }
          if (i < arr.length - 1) preview.appendChild(document.createTextNode("\n"));
        });
      }
    }
    return conv;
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

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      if (!input.value) return T.flashButton(copyBtn, "복사할 글 없음");
      T.copyText(render().text).then(function () {
        T.flashButton(copyBtn, "✓ 변환본 복사");
      });
    });
  }
  if (copyRawBtn) {
    copyRawBtn.addEventListener("click", function () {
      if (!input.value) return T.flashButton(copyRawBtn, "복사할 글 없음");
      T.copyText(input.value).then(function () {
        T.flashButton(copyRawBtn, "✓ 원본 복사");
      });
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
