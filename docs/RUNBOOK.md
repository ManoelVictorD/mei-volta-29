# Operacao do MEI Volta 29

Manual de plantao da vitrine que confere a volta ao Simei. Nao ha
servidor nosso: a pagina e estatica no GitHub Pages e o calculo
acontece no navegador. O relogio que manda e fiscal: DAS de dezembro
vencendo em 20/01/2027 e pedido de retorno so ate 29/01/2027.

## Publicar uma correcao da regra

1. Altere a regra em `src/mei_volta.py` e espelhe em
   `assets/app.js` no mesmo commit; divergencia entre nucleo e tela
   e o defeito mais grave deste produto.
2. Rode `python -m unittest discover -s tests`,
   `python scripts/quality.py` e `python scripts/qa_visual.py`.
3. Merge na branch principal dispara `.github/workflows/pages.yml`,
   que monta o `_site/` com `index.html`, `assets/`, `sw.js` e
   `.well-known/security.txt` e publica no Pages.
4. Confira a pagina ao vivo e o prazo exibido antes de anunciar.

## Saude da vitrine e da regra

O `uptime.yml` confere de hora em hora HTTP 200, o titulo e a
presenca de 29/01/2027 na pagina, alem do security.txt. Saude de
conteudo e outra camada: `scripts/quality.py` reprova quando a
validade de revisao de 2027-01-29 vence, e o workflow `frescor.yml`
roda essa checagem toda semana. Faixas conferidas: 81000, 97200 e
110000 reais de receita de 2026.

## Diagnostico de falha

- Pagina velha apos deploy: service worker em `sw.js` pode servir
  cache; suba a versao da constante CACHE junto da correcao.
- QA visual vermelho: compare `reports/qa-visual/` com
  `tests/visual-baselines/`; baseline nova so com revisao registrada
  via `python scripts/qa_visual.py --atualizar-baselines`.
- Axe vermelho: leia a violacao nomeada, contraste ja foi corrigido
  uma vez escurecendo o acento para #9a4515; nao desligue regra.
- Links mortos: `python3 scripts/check-links.py --retries 3` nomeia
  destino interno e externo definitivo; canario nunca e acessado.

## Rollback quando a regra sai errada

Reverta o commit inteiro, nucleo e tela juntos, e deixe o Pages
republicar; rollback parcial so da tela cria divergencia silenciosa.
Se a norma mudar de novo, rollback nao basta: registrar fonte nova,
atualizar validade em `scripts/quality.py` e o checklist. Apos
reverter, rode a suite e confira as tres fronteiras de receita na
pagina ao vivo.

## Escalacao e responsavel

Mantenedor: Manoel Victor Duarte. Seguranca pelo Private
Vulnerability Reporting conforme SECURITY.md, resposta em 7 dias.
Queda de disponibilidade vira issue do uptime; erro de prazo ou de
faixa e tratado como incidente de conteudo em INCIDENT-RESPONSE.md,
com prioridade maxima ate 29/01/2027.
