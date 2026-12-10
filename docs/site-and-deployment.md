# Site público e implantação

O site institucional fica em `site/` e é publicado pelo workflow de GitHub Pages
quando o conteúdo muda na branch `main`.

## Ativar o canal comercial

O endereço profissional de recebimento ainda não foi informado. Antes de divulgar
o site para captar clientes:

1. Copie `site/config.js.example` para `site/config.js`.
2. Configure um endereço profissional monitorado em `contactEmail`.
3. Não publique um endereço pessoal sem decidir que ele será público.
4. Faça commit de `site/config.js`.

Sem um endereço válido, o formulário informa que o canal está em configuração e
não tenta transmitir os dados. Com o endereço configurado, abre o aplicativo de
e-mail do visitante com o briefing preenchido para revisão e envio manual.

## GitHub Pages

Na primeira publicação, confirme em Settings → Pages que a origem é GitHub Actions.
O workflow valida a estrutura e os links internos antes de publicar.

## Privacidade e limites

O formulário não armazena nem envia dados a um servidor. Não há CRM hospedado,
login, cobrança ou envio automático de e-mail. Não use Issues públicos para receber
briefings ou dados pessoais. Não apresente estudos demonstrativos como trabalhos
de clientes, nem publique peças de clientes sem autorização expressa.
