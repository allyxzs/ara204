"""Página do ARA 204: roxo escuro, termômetro de tensão à direita,
roteiro em etapas verticais ao centro, cartões de vidro fosco."""

PAGINA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 204 · Conversas Difíceis</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;color:#f3eaff;background:#0d0518;
background-image:radial-gradient(760px 460px at 90% -10%,rgba(168,85,247,.34),transparent 60%),radial-gradient(640px 520px at -10% 110%,rgba(109,40,217,.30),transparent 60%)}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 34px;max-width:1320px;margin:auto}
.logo{display:flex;gap:14px;align-items:center}.bolha{width:46px;height:46px;border-radius:16px;background:linear-gradient(135deg,#c084fc,#7c3aed);display:grid;place-items:center;font-weight:900;box-shadow:0 0 34px rgba(168,85,247,.55)}
h1{font-size:22px;margin:0}h1 small{display:block;color:#b79ce0;font-weight:500;font-size:13px;margin-top:2px}
.selo{border:1px solid rgba(192,132,252,.5);color:#d8b4fe;border-radius:999px;padding:7px 14px;font-size:12px}
main{display:grid;grid-template-columns:360px 1fr 190px;gap:20px;padding:6px 34px 34px;max-width:1320px;margin:auto}
@media(max-width:1020px){main{grid-template-columns:1fr}}
.cartao{background:rgba(216,180,254,.07);border:1px solid rgba(216,180,254,.18);border-radius:26px;padding:22px;backdrop-filter:blur(18px)}
label{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#b79ce0}
input,textarea,select{width:100%;margin:7px 0 14px;background:rgba(10,4,24,.6);border:1px solid rgba(216,180,254,.25);border-radius:14px;color:#fff;padding:12px 14px;font-size:15px}
textarea{min-height:74px;resize:vertical}
button.acao{width:100%;border:0;border-radius:999px;padding:15px;font-size:16px;font-weight:900;background:linear-gradient(90deg,#c084fc,#7c3aed);color:#fff;cursor:pointer}
.etapas{position:relative;padding-left:34px}
.etapas:before{content:"";position:absolute;left:13px;top:14px;bottom:14px;width:3px;border-radius:3px;background:linear-gradient(#c084fc,#7c3aed)}
.etapa{position:relative;background:rgba(216,180,254,.07);border:1px solid rgba(216,180,254,.16);border-radius:20px;padding:16px 18px;margin-bottom:14px;backdrop-filter:blur(14px)}
.etapa:before{content:attr(data-n);position:absolute;left:-34px;top:16px;width:29px;height:29px;border-radius:50%;background:linear-gradient(135deg,#c084fc,#7c3aed);display:grid;place-items:center;font-weight:900;font-size:13px}
.etapa h3{margin:0 0 4px;font-size:17px}.etapa .obj{color:#b79ce0;font-size:13px;margin:0 0 8px}
.etapa .fala{line-height:1.55;background:rgba(168,85,247,.14);border-radius:12px;padding:10px 13px}
.etapa .evitar{color:#f0abfc;font-size:13px;margin:9px 0 0}
.termometro{text-align:center}
.tubo{width:54px;height:420px;margin:16px auto;border-radius:999px;background:rgba(255,255,255,.07);border:1px solid rgba(216,180,254,.3);display:flex;align-items:flex-end;overflow:hidden}
.mercurio{width:100%;background:linear-gradient(to top,#7c3aed,#c084fc,#f0abfc);transition:height .5s}
#tensao-num{font-size:54px;font-weight:900;line-height:1}
.termometro p{color:#b79ce0;margin:6px 0}
ul{line-height:1.65;color:#e9d5ff;padding-left:19px}
footer{color:#8b6fb8;text-align:center;padding:0 20px 28px;font-size:13px}
</style></head><body>
<header><div class="logo"><div class="bolha">204</div><h1>Conversas Difíceis<small>diálogos delicados com respeito e clareza</small></h1></div><span class="selo">local · privado · 127.0.0.1:2040</span></header>
<main>
<section class="cartao">
<label>Tema</label><input id="tema" value="os prazos do relatório semanal">
<label>Com quem (relação)</label><select id="relacao"><option>colega</option><option>chefia</option><option>parceiro</option><option>familia</option><option>amigo</option><option>cliente</option><option>vizinho</option></select>
<label>Nome da pessoa</label><input id="pessoa" value="Rafael">
<label>Fato observável</label><textarea id="fatos">nas últimas três semanas o relatório chegou na sexta à noite, depois do combinado de quinta</textarea>
<label>Como você se sente</label><input id="sentimentos" value="sobrecarregado">
<label>Pedido concreto</label><textarea id="pedido">enviar a primeira versão até quinta às 16h, ou me avisar na quarta se atrasar</textarea>
<button class="acao" id="planejar">Montar roteiro</button>
<ul id="riscos"></ul>
</section>
<section><div class="etapas" id="etapas"></div></section>
<section class="cartao termometro">
<label>Termômetro de tensão</label>
<div class="tubo"><div class="mercurio" id="mercurio" style="height:0%"></div></div>
<div id="tensao-num">–</div><p id="nivel">toque em montar roteiro</p>
</section>
</main>
<footer>Nada sai da sua máquina. Isto é preparação para conversar — não substitui terapia, mediação ou ajuda profissional em situações de risco.</footer>
<script>
async function planejar(){
 const r=await fetch("/api/planejar",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({
  tema:document.getElementById("tema").value,relacao:document.getElementById("relacao").value,
  pessoa:document.getElementById("pessoa").value,
  fatos:[document.getElementById("fatos").value],
  sentimentos:[document.getElementById("sentimentos").value],
  pedido:document.getElementById("pedido").value})});
 const d=await r.json();
 document.getElementById("mercurio").style.height=d.tensao+"%";
 document.getElementById("tensao-num").textContent=d.tensao;
 document.getElementById("nivel").textContent="tensão "+d.nivel;
 document.getElementById("etapas").innerHTML=d.etapas.map((e,i)=>
  '<article class="etapa" data-n="'+(i+1)+'"><h3>'+e.titulo+' · tensão '+e.tensao+'</h3><p class="obj">'+e.objetivo+
  '</p><div class="fala">“'+e.fala+'”</div><p class="evitar">Evitar: '+e.evitar+"</p></article>").join("");
 document.getElementById("riscos").innerHTML=d.riscos.map(x=>"<li>"+x+"</li>").join("");
}
document.getElementById("planejar").onclick=planejar;planejar();
</script></body></html>"""
