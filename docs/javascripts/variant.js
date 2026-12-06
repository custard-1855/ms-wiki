// 見た目の案の切替 (検証用)。?em=marker|text|underline、?af=pill|icon|stack で指定し、localStorage に保存する。
// ?em=reset で解除。新しい項目を足すときは KEYS に追記する。
(function () {
  var KEYS = ["em", "af"];
  var params = new URLSearchParams(location.search);
  KEYS.forEach(function (k) {
    var name = "variant-" + k;
    var v = params.get(k);
    if (v === "reset") localStorage.removeItem(name);
    else if (v) localStorage.setItem(name, v);
    var cur = localStorage.getItem(name);
    if (cur) document.documentElement.setAttribute("data-variant-" + k, cur);
    else document.documentElement.removeAttribute("data-variant-" + k);
  });
})();
