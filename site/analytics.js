// GoatCounter, cookie-free hosted analytics.
// Set this to your count URL, for example "https://cairn.goatcounter.com/count".
// Leave it as an empty string and no analytics script is added.
var CAIRN_GOATCOUNTER = "";

(function () {
  if (!CAIRN_GOATCOUNTER) return;
  var script = document.createElement("script");
  script.async = true;
  script.src = "https://gc.zgo.at/count.js";
  script.setAttribute("data-goatcounter", CAIRN_GOATCOUNTER);
  document.head.appendChild(script);
})();
