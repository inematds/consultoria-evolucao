# PLAYBOOK — da pasta vazia ao primeiro cliente atendido

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

Guia (o que é e por quê): https://inematds.github.io/consultoria-evolucao/guia/ · Kit: este repositório.

## 1. O que você vai construir

Uma pasta de trabalho de consultoria que vai do primeiro contato ao plano entregue: a sua oferta de 1 página com
preço, o formulário de entrada, o diagnóstico dos 4 portões, o pacote pós-reunião conferido em 8 itens e o contrato
de evolução com limite escrito. O ganho: você vende o diagnóstico na entrada, entrega o plano em até 1 hora e ensina a
equipe do cliente a cuidar, em vez de construir tudo e ficar de plantão.

```
oferta.html ──► link de pagamento ──► agenda ──► formulário (entrada.json + autorização)
                                                        │
                                   kit entrada --respostas (lacunas)
                                                        │
                              reunião ~90 min ──► portoes.json ──► kit portoes (1º portão quebrado)
                                                        │
                    transcrição + formulário ──► IA (skill pacote-pos-reuniao) ──► pacote.md
                                                        │
                               kit pacote --conferir (8/8) ──► envia ao cliente
                                                        │
                        kit resposta constroi ──► próximo passo ──► kit evolucao --contrato
```

## 2. Antes de começar

| item | versão / detalhe |
|---|---|
| Python | Python 3, sem bibliotecas extras (testado com 3.12.3 em Linux, 19/12/2026) |
| git | qualquer versão recente |
| Claude Code ou Codex | opcional, só para montar o pacote pela IA (usa a sua assinatura) |
| link de pagamento + agenda online | qualquer serviço que leve do pagamento à escolha do horário |
| custo do kit | zero (licença MIT) |

Dado de cliente só entra em IA com autorização dele e em ferramenta com o treino desligado (a opção que impede a
empresa da IA de usar os dados para treinar o modelo).

## 3. A árvore final

```
~/consultoria/
├── consultoria-evolucao/          # o kit (clonado no passo 1)
│   ├── kit/                       # o programa: portoes, preco, entrada, pacote, oferta, resposta, evolucao, equipe
│   ├── docs/                      # método, diagnóstico de ambiente, termo de dados, contrato de apoio
│   ├── skills/pacote-pos-reuniao/ # rotina do Claude Code que monta e confere o pacote
│   ├── exemplos/clinica/          # caso fictício completo, para treinar
│   └── tests/                     # 33 testes
├── minha-oferta.json              # a sua oferta (passo 3)
├── oferta.html                    # a página da oferta, gerada pelo kit (passo 3)
└── clientes/
    └── <cliente>/
        ├── entrada.json           # respostas do formulário (passo 5)
        ├── portoes.json           # o que você marcou na reunião (passo 7)
        ├── transcricao.txt        # transcrição da reunião gravada (passo 7)
        └── pacote.md              # o pacote entregue (passo 8)
```

## 4. Passos

### Passo 1 — Baixar o kit e rodar os testes
- **Objetivo:** ter o kit funcionando na sua máquina.
- **Quem faz:** 🧠 você (ou 🤖 a IA, com o seu sim).
```bash
mkdir -p ~/consultoria && cd ~/consultoria
git clone https://github.com/inematds/consultoria-evolucao
cd consultoria-evolucao && python3 -m unittest discover -s tests
```
- **Conferência:** `python3 -m unittest discover -s tests` → `Ran 33 tests … OK`.

### Passo 2 — Calcular o piso do seu preço
- **Objetivo:** saber o mínimo que um diagnóstico precisa cobrar com os SEUS números.
- **Quem faz:** 🧠 você.
```bash
python3 -m kit preco --renda 8000 --custo 1500 --horas 80
```
- **Conferência:** a última conta sai assim (números de exemplo; troque pelos seus):
```
= PISO DO DIAGNÓSTICO: R$ 475,00
```
O piso é chão, não teto. Use `--horas-diagnostico` se o seu diagnóstico leva mais ou menos de 4 horas.

### Passo 3 — Escrever a oferta de 1 página
- **Objetivo:** uma página com o que é, o que leva, para quem é, para quem não é e o preço.
- **Quem faz:** 🧠 você, ou 🤖 a IA com o prompt abaixo.
```bash
cd ~/consultoria
cp consultoria-evolucao/exemplos/clinica/oferta.json minha-oferta.json   # molde; edite os textos e o preço
cd consultoria-evolucao
python3 -m kit oferta ../minha-oferta.json --conferir
python3 -m kit oferta ../minha-oferta.json --html > ../oferta.html
```
Campos do `minha-oferta.json`: `titulo`, `duracao_min`, `moeda`, `preco`, `entrega` (lista), `para_quem` (lista),
`nao_para_quem` (lista), `link_pagamento`.

Prompt para o Claude Code/Codex:
```
Abra ~/consultoria/minha-oferta.json. Reescreva os textos para o meu público: <descreva quem você atende>.
Use o preço <seu piso ou acima>. Mantenha a lista "nao_para_quem" com pelo menos 2 itens. Não invente
resultado nem prometa renda. Depois rode, dentro de consultoria-evolucao, "python3 -m kit oferta
../minha-oferta.json --conferir" e corrija até sair "oferta ok".
```
- **Conferência:** `python3 -m kit oferta ../minha-oferta.json --conferir` → `oferta ok`.

### Passo 4 — Ligar pagamento e agenda
- **Objetivo:** quem paga cai direto na escolha do horário. Sem conversa grátis para "pegar ideia".
- **Quem faz:** 🧠 você, no seu meio de pagamento e no seu calendário.
- Escreva as regras na página da agenda: remarcar com 24 h de antecedência; a reunião é gravada.
- Ponha o link no campo `link_pagamento` e gere o `oferta.html` de novo (passo 3).
- **Conferência:** pague você mesmo um teste (ou use o modo de teste do serviço) e veja se chega à agenda.

### Passo 5 — Mandar o formulário e o termo de dados
- **Objetivo:** chegar à reunião sabendo o básico, com autorização para usar IA.
- **Quem faz:** 🧠 você.
```bash
python3 -m kit entrada               # as 7 perguntas + autorização (use --lingua en ou es se precisar)
```
Mande junto o modelo `docs/termo-consentimento.md` (adapte com quem cuida do jurídico). Guarde as respostas em
`~/consultoria/clientes/<cliente>/entrada.json`, com as chaves `vende`, `ferramentas`, `horas`, `clientes`, `medo`,
`tentou`, `objetivo` (veja `exemplos/clinica/entrada.json`).
- **Conferência:** `python3 -m kit entrada` → começa com `# Antes da nossa reunião` e termina com a linha de autorização.

### Passo 6 — Achar as lacunas antes da reunião
- **Objetivo:** saber o que perguntar.
- **Quem faz:** ⚙️ o kit (ou 🤖 a IA com `--prompt`).
```bash
python3 -m kit entrada --respostas ../clientes/<cliente>/entrada.json
```
- **Conferência** (com o exemplo): `python3 -m kit entrada --respostas exemplos/clinica/entrada.json` → duas listas,
  `JÁ SABEMOS` e `PERGUNTAR NA REUNIÃO` (na clínica fictícia: `clientes` e `tentou`).

### Passo 7 — Reunião de ~90 minutos com os 4 portões
- **Objetivo:** achar o primeiro portão quebrado: Atração → Conversão → Entrega → Retenção.
- **Quem faz:** 🧠 você conduz; ⚙️ o kit decide a ordem.
- Antes de qualquer ferramenta, os 2 filtros: isso é mesmo problema de IA? Como traz ou economiza dinheiro, numa frase?
```bash
python3 -m kit portoes --atracao não --conversao sim --entrega sim --retencao não --pedido entrega
# ou grave em ../clientes/<cliente>/portoes.json e rode:
python3 -m kit portoes ../clientes/<cliente>/portoes.json
```
Salve a transcrição da gravação em `../clientes/<cliente>/transcricao.txt`.
- **Conferência** (exemplo fictício): `python3 -m kit portoes exemplos/clinica/portoes.json` →
  `1. Atração … não  <-- PRIMEIRO QUEBRADO` e `Comece por: Atração`.

### Passo 8 — Pacote em até 1 hora
- **Objetivo:** o plano que o cliente segue sem você na sala.
- **Quem faz:** 🤖 a IA monta; ⚙️ o kit confere.
- Com o Claude Code: copie `skills/pacote-pos-reuniao/` para a pasta de skills do seu projeto (`.claude/skills/`) e peça:
```
Use a skill pacote-pos-reuniao com ../clientes/<cliente>/entrada.json e ../clientes/<cliente>/transcricao.txt.
O cliente autorizou o uso com treino desligado. Grave em ../clientes/<cliente>/pacote.md.
```
- Com outra IA: gere o pedido e cole nela.
```bash
python3 -m kit pacote --prompt --entrada ../clientes/<cliente>/entrada.json --transcricao ../clientes/<cliente>/transcricao.txt
python3 -m kit pacote --cliente "<nome do cliente>"     # o modelo em branco, se quiser escrever à mão
```
- **Conferência:** `python3 -m kit pacote --conferir ../clientes/<cliente>/pacote.md` → `nota 8/8`. Com o exemplo:
  `python3 -m kit pacote --conferir exemplos/clinica/pacote.md` → `nota 8/8`.

### Passo 9 — Responder "constrói para nós?" e oferecer o próximo passo
- **Quem faz:** 🧠 você.
```bash
python3 -m kit resposta              # todas as frases prontas
python3 -m kit resposta constroi     # a do "constrói para nós?"
```
- Próximo passo: treino 1 a 1, treino da equipe ou conselho mensal. Construção pesada vai para um construtor indicado.
- **Conferência:** `python3 -m kit resposta constroi` → `→ Posso construir, mas aí toda vez que algo mudar você vai depender de mim. …`

### Passo 10 — Contrato de evolução com limite escrito
- **Quem faz:** 🧠 você.
```bash
python3 -m kit evolucao --contrato          # o que entra e o que não entra
python3 -m kit evolucao --comparar          # tradicional × evolução contínua
python3 -m kit evolucao --reuso 40 20 4     # exemplo hipotético: troque pelos seus números
```
Use `docs/contrato-apoio.md` como base. Sem limite escrito, você vira o suporte técnico das empresas.
- **Conferência:** `python3 -m kit evolucao --contrato` → `O contrato de apoio INCLUI:` … `NÃO INCLUI (escreva no contrato):`.

### Passo 11 — Ensinar a equipe: a trilha de 4 encontros
- **Quem faz:** 🧠 você, com quem faz o trabalho na empresa (não com o TI).
```bash
python3 -m kit equipe                      # por que não vender software, software × equipe e a trilha
python3 -m kit resposta vende_software     # a frase para "por que você não vende um sistema pronto?"
```
Software hoje se faz e se copia em dias com IA; o que ninguém copia é a equipe que conhece o fluxo sabendo usar IA.
Nos 4 encontros, a pessoa instala um agente de terminal (Claude Code ou Codex), escreve o fluxo num arquivo que o
agente lê, faz a primeira tarefa conferindo num caso real e aprende a pedir ao agente que leia o erro quando algo quebra.
Você atende várias empresas com o mesmo método: é aí que está a escala.
- **Conferência:** `python3 -m kit equipe` → `TRILHA DA EQUIPE (4 encontros)` com 4 itens, o 1º citando `Claude Code ou Codex`.

## 5. Agendamento e monitoramento

O kit não tem timer: cada passo roda quando você atende um cliente. O que vale acompanhar:
- uma pasta por cliente em `~/consultoria/clientes/`, com o `pacote.md` conferido em 8/8;
- a data da reunião e a hora do envio do pacote (a meta é até 1 hora depois);
- no contrato de evolução, a reunião mensal na sua agenda.

## 6. Quando der errado

| sintoma | causa | correção |
|---|---|---|
| `oferta` aponta falta de preço ou de "para quem não é" | campo vazio no JSON | preencha `preco` e ao menos um item em `nao_para_quem` (o kit mostra `ERRO  falta …`) |
| `pacote --conferir` dá menos de 8/8 | seção faltando ou conta sem premissa | o kit lista o item; peça à IA para completar só ele |
| a IA escreve número que o cliente não disse | prompt sem a regra das premissas | use o `pacote --prompt`, que já traz "número sem fonte vira premissa" |
| `python3: command not found` | Python não instalado | instale o Python 3 (a IA faz com o seu sim) |
| o cliente não autorizou a IA | — | faça o pacote à mão com `pacote --cliente` e confira com `--conferir` |

## 7. Próximos passos

- Treine o método com a clínica fictícia (`exemplos/clinica/`) e depois com uma empresa conhecida.
- Para quem já montou IA, use o roteiro `docs/diagnostico-ambiente.md` (só ler e mapear; consertar é o passo seguinte).
- Atenda em inglês ou espanhol: `--lingua en|es` em `portoes`, `entrada` e `resposta`.
- Leve o cliente pela escada: usar IA → construir agentes → orquestrar → operar sistemas autônomos → sistemas que se
  aperfeiçoam ([Futuro 2028](https://inematds.github.io/futuro2028/guia/)).
