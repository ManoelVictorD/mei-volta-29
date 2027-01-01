# Resposta a incidentes: MEI Volta 29

## O que conta como incidente aqui

A vitrine e estatica e o calculo roda no navegador de quem usa, sem
servidor nosso e sem dado pessoal guardado. Incidente e: pagina fora
do ar, regra ou prazo errados na tela, fonte vencida apresentada
como atual, ou relato de vulnerabilidade no repositorio. O prazo de
29/01/2027 torna erro de conteudo tao grave quanto queda: quem
confia num prazo errado perde a porta de volta ao Simei.

## Primeiros passos

1. Confirmar o sintoma na pagina ao vivo e no workflow de uptime.
2. Se for numero ou prazo errado, corrigir primeiro a fonte
   declarada e a regra em `src/mei_volta.py`, nunca so o texto da
   tela, para nucleo e interface nao divergirem.
3. Rodar `python -m unittest discover -s tests` e
   `python scripts/quality.py` antes de publicar a correcao.
4. Publicar pelo merge na branch principal e conferir o deploy do
   GitHub Pages ate o fim.

## Comunicacao e registro

Relato de seguranca chega pelo Private Vulnerability Reporting do
GitHub, conforme SECURITY.md, com resposta em ate 7 dias. Issue de
alerta do uptime registra queda de disponibilidade e so fecha apos
check horario verde. Correcao de regra ganha nota no CHANGELOG com
fonte e data, porque o recorte fiscal muda por norma nova.

## Pos-incidente

Registrar causa, impacto em quem usou a ferramenta no periodo e o
gate que passa a pegar o caso: teste de fronteira, frescor, contrato
ou QA visual. Incidente sem gate novo e incidente que volta.
