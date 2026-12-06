// 本文の画像をクリックすると、原寸の画像を新しいタブで開く
(function () {
  var sel = ".md-typeset > p > img, .md-typeset li > img, .md-typeset li > p > img"
  document.querySelectorAll(sel).forEach(function (img) {
    if (img.closest("a")) return
    var a = document.createElement("a")
    a.className = "ms-zoom"
    a.href = img.currentSrc || img.src
    a.target = "_blank"
    a.rel = "noopener"
    a.title = "クリックで原寸を開く"
    img.parentNode.insertBefore(a, img)
    a.appendChild(img)
  })
})()
