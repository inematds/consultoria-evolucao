# O método, em uma página

**Ideia central:** construir para o cliente está ficando barato todo mês, e quem só constrói vira suporte técnico de
plantão. O que fica caro (e raro) é alguém que entende o negócio, diz em que ordem a IA entra, o que deixar quieto,
e ensina a equipe a cuidar sozinha. O gargalo da IA nas empresas é educação, não tecnologia.

## As 4 paredes de quem vende construção
| parede | o que acontece |
|---|---|
| O cliente não sabe o que precisa | você faz horas de levantamento de graça para "ganhar" o projeto |
| A empresa é bagunçada por dentro | ferramentas que não conversam, planilha antiga, senha que ninguém acha: 2 horas viram 2 semanas |
| A automação quebra | às 21 h, no seu e-mail; com 5 clientes no mensal, seu fim de semana some |
| Construir fica mais barato | uma frase no Claude Code faz hoje o que levava horas; você compete com ferramenta e freelancer barato |

## A troca
1. **Diagnóstico pago** na entrada (o levantamento É o produto).
2. **Pacote em até 1 hora** depois da reunião (o cliente paga pelo depois).
3. **Ensinar** a pessoa ou a equipe a montar e cuidar (treino 1 a 1, treino da equipe, conselho mensal).
4. **Evolução contínua**: um contrato de apoio com limite escrito, em que você traz a próxima descoberta.
5. Construção pesada que o cliente não quer aprender: indique um construtor de confiança.

## Dois tipos de diagnóstico
- **De negócio** (quem quer começar): onde a IA economiza tempo ou traz dinheiro, em que ordem, o que deixar quieto.
  Metade do valor é dizer o que NÃO automatizar ("aqui você não precisa de IA, precisa de um formulário").
- **De ambiente de IA** (quem já montou algo): ver `diagnostico-ambiente.md`. No diagnóstico você só lê e mapeia;
  consertar é o passo seguinte, pago.

## Os 4 portões (`python3 -m kit portoes`)
Atração → Conversão → Entrega → Retenção. Conserta-se o **primeiro** quebrado. Exemplo: a clínica pede IA para o
administrativo, mas a agenda está pela metade: o portão quebrado é Atração; o administrativo vai para a lista do depois.
Antes de recomendar qualquer ferramenta: (1) isso é mesmo problema de IA? (2) como traz ou economiza dinheiro, numa frase?

## O fluxo do diagnóstico
página da oferta com preço → link de pagamento → agenda → formulário de entrada (`kit entrada`) → a IA aponta as
lacunas → reunião de ~90 min gravada → pacote (`kit pacote`, skill `pacote-pos-reuniao`) em até 1 hora → próximo passo.

## Preço (`python3 -m kit preco`)
Sem número mágico. Piso = (renda desejada + custo do negócio) ÷ horas que você entrega, × horas de um diagnóstico.
O piso é chão, não teto. Comece num valor um pouco desconfortável, entregue bem, peça depoimento na hora, suba.

## A escada do cliente
Hoje ele aprende a usar IA; amanhã, a construir agentes; depois, a orquestrar agentes, operar sistemas autônomos e
sistemas que se aperfeiçoam. É a escada AL1–AL5 do [Futuro 2028](https://inematds.github.io/futuro2028/guia/).
Quanto mais você capacita, menos ele precisa de você para executar e mais pronto fica para a próxima descoberta.

## Sua semana 1
1. Escreva a oferta de 1 página (`exemplos/clinica/oferta.json` como molde) e confira: `kit oferta --conferir`.
2. Monte o link de pagamento que leva à agenda.
3. Treine os 4 portões numa empresa que você conhece (de um amigo serve).
