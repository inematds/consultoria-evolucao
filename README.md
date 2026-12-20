# consultoria-evolucao

[![Consultoria Evolução — venda o diagnóstico](guia/assets/banner.jpg)](https://inematds.github.io/consultoria-evolucao/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Kit grátis do INEMA para quem quer trabalhar com IA **atendendo clientes**, sem virar a pessoa que constrói tudo e
fica de plantão quando quebra. Você vende o diagnóstico (pago, na entrada), entrega o plano em até 1 hora e ensina
a equipe do cliente a montar e cuidar. Depois, segue com ele num contrato de evolução contínua. Não precisa
programar: o kit roda no terminal com Python 3 em português; os 4 portões, o formulário de entrada, as frases prontas e a trilha da equipe saem também em inglês e espanhol.

## Por que ensinar a equipe, e não vender software

Com IA, criar um sistema ficou fácil, e copiar também: basta olhar uma solução pronta e pedir à IA uma igual. Um SaaS
ou software feito para uma empresa não segura mais o preço. O que ninguém copia é quem está dentro da empresa e
entende o cliente, o fluxo e as exceções. Essa pessoa só precisa aprender IA, e com um agente de terminal (Claude
Code ou Codex) e os sistemas de agentes isso ficou fácil: ela descreve o fluxo em português e o agente faz.

Por isso o seu trabalho é **mentorar, dar consultoria e treinar a equipe**. Você atende várias empresas com o mesmo
método, e cada uma passa a aplicar IA no que já entende. `python3 -m kit equipe` mostra os motivos, a comparação
vender software × ensinar a equipe e a trilha de 4 encontros.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/consultoria-evolucao/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=qEPCdOa85k0
🎬 Vídeo: https://www.youtube.com/watch?v=TdUI73_xIQ8

Construir do zero, da pasta vazia ao primeiro cliente atendido: [PLAYBOOK.md](PLAYBOOK.md)

## O processo, do início ao fim

| passo | o quê | comando | quem |
|---|---|---|---|
| 1 | Calcular o piso do seu preço | `python3 -m kit preco --renda 8000 --custo 1500 --horas 80` | 🧠 você |
| 2 | Escrever a oferta de 1 página e conferir | `python3 -m kit oferta minha-oferta.json --conferir` e `--html > oferta.html` | 🧠 você |
| 3 | Link de pagamento que leva à agenda | no seu meio de pagamento e no seu calendário | 🧠 você |
| 4 | Mandar o formulário de entrada e o termo de dados | `python3 -m kit entrada` + `docs/termo-consentimento.md` | 🧠 você |
| 5 | Achar as lacunas antes da reunião | `python3 -m kit entrada --respostas cliente.json` (ou `--prompt` para a IA) | ⚙️ kit / 🤖 IA |
| 6 | Reunião de ~90 min com os 4 portões | `python3 -m kit portoes --atracao não --conversao sim --pedido entrega` | 🧠 você |
| 7 | Pacote em até 1 hora | skill `skills/pacote-pos-reuniao` no Claude Code, ou `python3 -m kit pacote --prompt …` | 🤖 IA |
| 8 | Conferir o pacote antes de enviar | `python3 -m kit pacote --conferir pacote.md` (precisa 8/8) | ⚙️ kit |
| 9 | Responder "constrói para nós?" e oferecer o próximo passo | `python3 -m kit resposta constroi` | 🧠 você |
| 10 | Contrato de evolução contínua com limite escrito | `python3 -m kit evolucao --contrato` · `docs/contrato-apoio.md` | 🧠 você |
| 11 | Ensinar a equipe: trilha de 4 encontros (terminal e agentes) | `python3 -m kit equipe` · `python3 -m kit resposta vende_software` | 🧠 você |

## Começar em 1 minuto

```bash
git clone https://github.com/inematds/consultoria-evolucao && cd consultoria-evolucao
python3 -m kit portoes exemplos/clinica/portoes.json
python3 -m unittest discover -s tests      # 33 testes
```

Saída do primeiro comando (exemplo fictício de uma clínica que pediu IA para o administrativo):

```
1. Atração     Gente suficiente encontra a empresa?                 não  <-- PRIMEIRO QUEBRADO
2. Conversão   Quem encontra diz sim?                               sim
3. Entrega     A empresa entrega sem se afogar?                     sim
4. Retenção    Os clientes voltam, compram de novo ou indicam?      não

Comece por: Atração — conteúdo, presença local, indicação, anúncio com freio.
O cliente pediu Entrega, mas o portão quebrado vem antes. Diga isso com franqueza: é o que gera confiança.
```

## Comandos

| comando | o que faz |
|---|---|
| `portoes` | diagnóstico dos 4 portões (atração, conversão, entrega, retenção): o primeiro quebrado, a lista do depois e os 2 filtros antes de qualquer ferramenta; `--lingua en/es` |
| `preco` | piso do preço do diagnóstico pela sua renda, custo e horas reais |
| `entrada` | formulário de entrada (7 perguntas + autorização de dados) em pt/en/es; com `--respostas`, o que já se sabe e o que perguntar |
| `pacote` | modelo do pacote pós-reunião, prompt para a IA e nota 0–8 de um pacote pronto |
| `oferta` | confere a oferta de 1 página (preço na página, para quem não é) e gera Markdown ou HTML |
| `resposta` | frases prontas: "constrói para nós?", "conversa grátis?", "aqui não precisa de IA", "o portão vem antes", "por que não vende um sistema pronto?", fecho do contrato |
| `evolucao` | o ciclo de evolução contínua, tradicional × evolução, o contrato de apoio e a conta do reuso |
| `equipe` | por que ensinar a equipe e não vender software, a comparação e a trilha de 4 encontros com terminal e agentes; `--lingua en/es` |

## Conteúdo

| pasta | o quê |
|---|---|
| `kit/` | o programa (Python 3, sem dependências) |
| `docs/metodo.md` | o método em uma página |
| `docs/diagnostico-ambiente.md` | roteiro do diagnóstico de quem já montou IA (só ler e mapear) |
| `docs/termo-consentimento.md` | modelo de autorização para usar os dados do cliente com IA |
| `docs/contrato-apoio.md` | o que entra e o que não entra no contrato de evolução |
| `skills/pacote-pos-reuniao/` | skill do Claude Code que monta e confere o pacote |
| `exemplos/clinica/` | caso fictício completo (portões, formulário, oferta, pacote 8/8) |
| `PLAYBOOK.md` | da pasta vazia ao primeiro cliente atendido |

## Cuidados

- Dado de cliente só entra em IA com autorização dele e em ferramenta com treino desligado.
- O exemplo da clínica é inventado. Os números do kit são contas suas, não promessa de renda.
- A escada do cliente (de usar IA a sistemas que se cuidam) é a AL1–AL5 do [Futuro 2028](https://inematds.github.io/futuro2028/guia/).

Projetos e cursos gratuitos: https://inema.club · Licença MIT.
