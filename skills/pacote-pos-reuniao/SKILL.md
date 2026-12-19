---
name: pacote-pos-reuniao
description: Monta o pacote pós-reunião de um diagnóstico de IA (resumo, primeiro portão quebrado, 3 oportunidades, o que já funciona, o que deixar quieto, contas com premissas, plano 30/60/90, próximo passo) a partir do formulário de entrada e da transcrição. Use quando terminar uma reunião de diagnóstico e quiser entregar o pacote em até 1 hora.
---

# Pacote pós-reunião

Antes de tudo: o cliente autorizou usar o formulário e a gravação numa ferramenta de IA? A ferramenta está com o
treino desligado? Se a resposta for "não" ou "não sei", pare e peça a autorização (modelo em
`docs/termo-consentimento.md`).

1. Leia o formulário de entrada e a transcrição que o usuário indicar.
2. Rode `python3 -m kit pacote --prompt --entrada <formulario> --transcricao <transcricao>` e siga o prompt que ele
   imprime: só o que está nos dois arquivos, número sem fonte vira premissa, "a confirmar com o cliente" quando faltar.
3. Use os 4 portões (`python3 -m kit portoes`) para decidir o primeiro portão quebrado; a ordem das oportunidades
   segue esse portão, não o pedido do cliente.
4. Grave o pacote em `pacotes/<cliente>-<data>.md` e confira: `python3 -m kit pacote --conferir <arquivo>` precisa dar
   8/8 sem alerta. Corrija até passar.
5. Devolva ao usuário o caminho do arquivo e as 3 oportunidades em uma linha cada. Não envie nada ao cliente sozinho.
