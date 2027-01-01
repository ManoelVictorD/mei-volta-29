"use strict";

function calcular(v){
  const receita=Number(v.receita), meses=Number(v.meses);
  if(!(receita>=0)||meses<1||meses>12) return {erro:"Confira receita e meses."};
  let faixa, leitura, elegivel=true;
  if(receita<=81000){faixa="Dentro do limite antigo";leitura="Cabe no limite de R$ 81 mil de 2026.";}
  else if(receita<=97200){faixa="Tolerância de 20 por cento";leitura="Desenquadramento sem retroagir.";}
  else if(receita<=110000){faixa="Porta de volta de janeiro";leitura="Pedir opção ou retorno ao Simei até 29/01/2027.";}
  else{faixa="Acima do limite novo";leitura="A porta de volta não alcança este caso.";elegivel=false;}
  return {titulo:faixa, linhas:[leitura,
    "Limite proporcional aos meses: R$ "+(110000*meses/12).toFixed(2),
    "DAS de dezembro/2026 vence em 20/01/2027.",
    v.pendencias?"Regularizar pendências antes do pedido.":"Sem pendência declarada.",
    "Pedido só no Portal do Simples Nacional. Nunca passe a senha do Gov.br."],
    selo:elegivel?"Elegível no recorte":"Fora do recorte"};
}

function caixaResultado() {
  return document.getElementById("resultado");
}

function mostrarVazio(mensagem) {
  const caixa = caixaResultado();
  caixa.dataset.estado = "vazio";
  caixa.removeAttribute("aria-busy");
  caixa.replaceChildren();
  const p = document.createElement("p");
  p.className = "vazio";
  p.textContent = mensagem;
  caixa.append(p);
}

function mostrarCarregando() {
  const caixa = caixaResultado();
  caixa.dataset.estado = "carregando";
  caixa.setAttribute("aria-busy", "true");
  caixa.replaceChildren();
  const p = document.createElement("p");
  p.textContent = "Carregando a conferência da receita e do prazo...";
  caixa.append(p);
}

function mostrar(r) {
  const caixa = caixaResultado();
  caixa.removeAttribute("aria-busy");
  caixa.replaceChildren();
  if (r.erro) {
    caixa.dataset.estado = "erro";
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  caixa.dataset.estado = "pronto";
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}

function lerCampos() {
  return {
    receita: document.getElementById("f-receita").value,
    meses: document.getElementById("f-meses").value,
    pendencias: document.getElementById("f-pendencias").checked
  };
}

document.getElementById("btn-calcular").addEventListener("click", () => {
  const v = lerCampos();
  if (v.receita === "" || v.meses === "") {
    mostrarVazio("Nenhum cálculo ainda: preencha a receita bruta de 2026 e os meses de atividade para conferir a faixa.");
    return;
  }
  mostrarCarregando();
  setTimeout(() => mostrar(calcular(v)), 150);
});
