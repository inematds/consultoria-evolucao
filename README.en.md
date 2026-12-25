# consultoria-evolucao

[![Consultoria Evolução — sell the diagnosis](guia/assets/banner-en.jpg)](https://inematds.github.io/consultoria-evolucao/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free kit from INEMA for people who want to work with AI **by serving clients**. You can do it without building everything yourself or being on call when something breaks. You sell an upfront diagnosis, deliver the plan within an hour, and teach the client’s team how to set up and maintain the system. Then you keep working with them under an ongoing improvement agreement. You don’t need to code. The kit runs in the terminal with Python 3 in Portuguese; the four gates, the intake form, the ready-made replies and the team track also come in English and Spanish.

## Why teach the team instead of selling software

With AI, it's easy to build or copy a system: show AI an existing solution and ask it to make one just like it. A SaaS
product or custom software can no longer command the same price. The people no one can copy are the ones inside the company who
understand the customer, the workflow, and the exceptions. All they need to learn is how to use AI, and agent systems make that easy. With a terminal agent (Claude
Code or Codex), they describe the workflow in plain language and the agent does the work.

That's why your job is to **mentor, consult, and train the team**. You work with multiple companies using the same
method, and each company starts applying AI to work it already understands. `python3 -m kit equipe --lingua en` explains why,
compares selling software with teaching the team, and lays out the 4-session team track.

## 📖 User guide

Full guide (landing page and step-by-step instructions): **https://inematds.github.io/consultoria-evolucao/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=qEPCdOa85k0
🎬 Video: https://www.youtube.com/watch?v=TdUI73_xIQ8

Start from scratch, from an empty folder to serving your first client: [PLAYBOOK.en.md](PLAYBOOK.en.md)

## How much it costs

The guide and the kit are free, and the kit's programs don't charge for use. For the AI to write the draft, you use your Claude Code or Codex subscription. The payment link and the scheduling tool are services you choose, and they may charge a fee: check the price on the official website.

- **🧠 AI:** Rewrites the offer, points out gaps in the intake form, and puts together the post-meeting package. It's optional and uses your plan's limit.
- **⚙️ Software, no AI:** The minimum price, the 4 gates, the intake form, the ready-to-use phrases, and the package score all run on your computer with Python 3, without using any AI.
- **🔌 External service:** The kit doesn't call any API. The payment link and the online scheduling tool are separate services that you choose, and they may charge a fee.

## What’s in the kit

This kit helps you work with businesses on AI by selling the diagnosis, delivering a clear plan, and teaching the team to handle things themselves, without having to be on call when something breaks. Here’s what you get:

**The main pieces**

- **[4-gate diagnosis](kit/portoes.py)**: shows you the first broken gate in the business: Reach, Conversion, Delivery, or Return. You answer yes or no for each gate.
- **[Intake form](kit/entrada.py)**: gives the client 7 questions and asks for permission to use their data with AI, then flags missing or vague answers and suggests what to ask next.
- **[Post-meeting package](kit/pacote.py)**: gives you a template for the client’s plan and a ready-to-use prompt for your AI, then checks the package against all 8 criteria.
- **[Claude Code workflow (in Portuguese)](skills/pacote-pos-reuniao/SKILL.md)**: guides the AI through assembling the package from the intake form and transcript and checking its score, with you in charge of sending it.
- **[Minimum price calculator](kit/preco.py)**: calculates the minimum you should charge for a diagnosis based on your income goal, costs, and available hours.
- **[1-page offer](kit/oferta.py)**: checks that your offer spells out the price, who it fits, and who should skip it, then generates the page with a payment button.
- **[Ready-to-use phrases](kit/respostas.py)**: gives you 6 replies for tricky moments, like when a client asks, "Can you build it for us?" The replies come in Portuguese, English, and Spanish.
- **[Team training plan](kit/equipe.py)**: explains why teaching is an alternative to selling software and outlines 4 sessions to help the team learn to use AI.

**What else is included**

- **[Ongoing improvement and support limits](kit/evolucao.py)**: lays out the steps after the diagnosis and what to include or leave out of the contract so you don’t end up on call.
- **[Templates and scripts you can adapt](docs)**: brings together the data permission form, a checklist of what the support contract covers, a quick guide to the method, and a script for clients who already use AI.
- **[Clinic example](exemplos/clinica)**: gives you a complete fictional case to practice with, including the intake form, the 4 gates, the 1-page offer, and a post-meeting package that scores 8 out of 8.
- **[Playbook](PLAYBOOK.en.md)**: takes you from an empty folder to serving your first client in 11 steps, with guidance on what to do when things go wrong.

## The process from start to finish

| Step | What to do | Command | Who |
|---|---|---|---|
| 1 | Calculate your minimum price | `python3 -m kit preco --renda 8000 --custo 1500 --horas 80` | 🧠 You |
| 2 | Write and check your one-page offer | `python3 -m kit oferta minha-oferta.json --conferir` and `--html > oferta.html` | 🧠 You |
| 3 | Set up a payment link that leads to your booking page | In your payment service and calendar | 🧠 You |
| 4 | Send the intake form and the data consent form | `python3 -m kit entrada` + `docs/termo-consentimento.md` | 🧠 You |
| 5 | Find gaps before the meeting | `python3 -m kit entrada --respostas cliente.json` (or `--prompt` to get the prompt for the AI) | ⚙️ Kit / 🤖 AI |
| 6 | Run a roughly 90-minute meeting covering the four gates | `python3 -m kit portoes --atracao não --conversao sim --pedido entrega` | 🧠 You |
| 7 | Prepare the package within an hour | Claude Code skill `skills/pacote-pos-reuniao` or `python3 -m kit pacote --prompt …` | 🤖 AI |
| 8 | Check the package before sending it | `python3 -m kit pacote --conferir pacote.md` (must score 8/8) | ⚙️ Kit |
| 9 | Answer “Can you build it for us?” and offer the next step | `python3 -m kit resposta constroi` | 🧠 You |
| 10 | Put the scope limits in writing in the ongoing improvement agreement | `python3 -m kit evolucao --contrato` · `docs/contrato-apoio.md` | 🧠 You |
| 11 | Teach the team: a 4-session team track (the terminal and agents) | `python3 -m kit equipe --lingua en` · `python3 -m kit resposta vende_software --lingua en` | 🧠 you |

## Get started in one minute

```bash
git clone https://github.com/inematds/consultoria-evolucao && cd consultoria-evolucao
python3 -m kit portoes exemplos/clinica/portoes.json
python3 -m unittest discover -s tests      # 33 tests
```

Output from the first kit command (a fictional clinic that asked for AI to help with administrative work):

```
1. Atração     Gente suficiente encontra a empresa?                 não  <-- PRIMEIRO QUEBRADO
2. Conversão   Quem encontra diz sim?                               sim
3. Entrega     A empresa entrega sem se afogar?                     sim
4. Retenção    Os clientes voltam, compram de novo ou indicam?      não

Comece por: Atração — conteúdo, presença local, indicação, anúncio com freio.
O cliente pediu Entrega, mas o portão quebrado vem antes. Diga isso com franqueza: é o que gera confiança.
```

## Commands

| Command | What it does |
|---|---|
| `portoes` | Diagnoses the four gates (reach, conversion, delivery, and return). Identifies the first broken gate, lists what can wait, and applies two filters before choosing any tool. Use `--lingua en/es` for English or Spanish. |
| `preco` | Calculates the minimum diagnosis price based on your income, costs, and actual hours. |
| `entrada` | Provides the intake form (seven questions plus data consent) in Portuguese, English, and Spanish. With `--respostas`, it shows what you already know and what to ask. |
| `pacote` | Provides a post-meeting package template and the prompt for the AI. Scores a completed package from 0 to 8. |
| `oferta` | Checks the one-page offer, including whether it shows the price and says who it’s unsuitable for. Generates Markdown or HTML. |
| `resposta` | Gives you ready-to-use replies to “Can you build it for us?” and “Can we talk for free?” It also helps you explain when AI is unnecessary, explain why the gate comes first, and close the deal. |
| `evolucao` | Explains the ongoing improvement cycle, compares it with traditional consulting, and covers the support agreement and how to calculate the value of reuse. |
| `equipe` | why to teach the team instead of selling software, how the two compare, and the 4-session team track on the terminal and agents; `--lingua en/es` |

## Contents

| Path | What’s inside |
|---|---|
| `kit/` | The program (Python 3, no dependencies) |
| `docs/metodo.md` | The method on one page (in Portuguese) |
| `docs/diagnostico-ambiente.md` | Diagnosis checklist for clients who already use AI (review and map their setup) (in Portuguese) |
| `docs/termo-consentimento.md` | Consent form template for using client data with AI (in Portuguese) |
| `docs/contrato-apoio.md` | What the ongoing improvement agreement covers and excludes (in Portuguese) |
| `skills/pacote-pos-reuniao/` | Claude Code skill that builds and checks the package |
| `exemplos/clinica/` | Complete fictional case (gates, intake form, offer, and a package that scores 8/8) |
| `PLAYBOOK.en.md` | From an empty folder to serving your first client |

## Precautions

- Use client data with AI only with the client’s permission and only in a tool with model training turned off.
- The clinic example is fictional. The kit calculates figures from your inputs. It makes no income promises.
- The client’s path from using AI to running systems that can maintain themselves follows levels AL1–AL5 in [Futuro 2028](https://inematds.github.io/futuro2028/guia/).

Free projects and courses at https://inema.club · MIT License.