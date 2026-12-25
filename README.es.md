# consultoria-evolucao

[![Consultoría Evolución — vende el diagnóstico](guia/assets/banner-es.jpg)](https://inematds.github.io/consultoria-evolucao/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Kit gratis de INEMA para quienes quieren trabajar con IA **atendiendo a clientes** sin tener que construirlo todo
ni estar de guardia cuando algo falla. Cobras el diagnóstico por adelantado. Entregas el plan en una hora como
máximo y le enseñas al equipo del cliente a implementar y mantener la solución. Después, sigues trabajando con
el cliente mediante un contrato de evolución continua. No necesitas programar. El kit funciona en la terminal
con Python 3 en portugués; las 4 puertas, el formulario de entrada, las frases listas y la ruta del equipo también salen en inglés y español.

## Por qué enseñar al equipo en vez de vender software

Con IA, crear un sistema es más fácil, y copiarlo también: basta con mirar una solución que ya existe y pedirle a la IA
que haga una igual. Un SaaS o un software hecho a medida para una empresa ya no puede mantener su precio. Lo que nadie
puede copiar es a quien trabaja en la empresa y conoce al cliente, el flujo de trabajo y las excepciones. Esa persona
solo necesita aprender a usar IA. Con un agente de terminal (Claude Code o Codex) y los sistemas de agentes, ahora es fácil:
describe el flujo en español y el agente hace el trabajo.

Por eso tu trabajo consiste en **orientar, dar consultoría y capacitar al equipo**. Atiendes a varias empresas con el mismo
método, y cada una empieza a aplicar IA en lo que ya conoce. `python3 -m kit equipe --lingua es` muestra los motivos, la comparación
entre vender software y enseñar al equipo, y la ruta de 4 encuentros.

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso): **https://inematds.github.io/consultoria-evolucao/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=qEPCdOa85k0
🎬 Vídeo: https://www.youtube.com/watch?v=TdUI73_xIQ8

Cómo empezar desde cero, de la carpeta vacía al primer cliente atendido: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Cuánto cuesta

La guía y el kit son gratuitos y sus programas no cobran por uso. Para que la IA redacte el borrador, usas tu suscripción de Claude Code o Codex. El enlace de pago y la agenda son servicios que tú eliges y pueden tener comisión: revisa el precio en el sitio oficial.

- **🧠 IA:** Reescribe la propuesta, señala los vacíos del formulario y prepara el paquete posterior a la reunión. Es opcional y consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El precio mínimo, las 4 puertas, el formulario, las frases listas para usar y la calificación del paquete se ejecutan en tu computadora con Python 3, sin gastar IA.
- **🔌 Servicio externo:** El kit no llama a ninguna API. El pago y la agenda en línea son servicios aparte, elegidos por ti, y pueden cobrar comisión.

## Qué incluye el kit

Este kit te ayuda a atender a empresas con IA: vendes el diagnóstico, entregas un plan claro y enseñas al equipo a hacerse cargo, sin tener que estar de guardia cuando algo falla. Para eso, recibes lo siguiente:

**Las partes principales**

- **[Diagnóstico de las 4 puertas](kit/portoes.py)**: muestra cuál es la primera puerta rota de la empresa: Atracción, Conversión, Entrega o Retención. Tú respondes sí o no.
- **[Formulario inicial](kit/entrada.py)**: incluye 7 preguntas para el cliente y la autorización para usar sus datos con IA. Después señala qué preguntas quedaron sin respuesta, cuáles se respondieron de forma vaga y qué falta preguntar.
- **[Paquete posterior a la reunión](kit/pacote.py)**: incluye la plantilla del plan para el cliente y la instrucción lista para usar con tu IA. Luego verifica que el paquete incluya las 8 partes.
- **[Rutina para Claude Code (en portugués)](skills/pacote-pos-reuniao/SKILL.md)**: guía a la IA para que arme el paquete con el formulario y la transcripción, compruebe la calificación y espere tu autorización antes de enviar cualquier cosa.
- **[Calculadora del precio mínimo](kit/preco.py)**: calcula cuánto debes cobrar como mínimo por un diagnóstico según lo que quieres ganar, tus costos y tus horas de trabajo.
- **[Oferta de 1 página](kit/oferta.py)**: verifica que tu oferta indique el precio, para quién es y para quién no, y genera la página con el botón de pago.
- **[Frases listas para usar](kit/respostas.py)**: incluye 6 respuestas para momentos difíciles, por ejemplo, cuando te preguntan «¿Lo puedes hacer por nosotros?». Están en portugués, inglés y español.
- **[Plan para capacitar al equipo](kit/equipe.py)**: explica por qué conviene enseñar en vez de vender software y describe 4 sesiones para que el equipo aprenda a usar IA.

**Qué más incluye**

- **[Mejora continua y límites del soporte](kit/evolucao.py)**: enumera los pasos que siguen al diagnóstico y detalla qué incluir y qué dejar fuera del contrato para que no tengas que estar de guardia.
- **[Plantillas y guías para adaptar](docs)**: reúne el documento de autorización para usar los datos con IA, la lista de lo que cubre el contrato de soporte, el resumen del método y la guía para quienes ya usan IA.
- **[Ejemplo de la clínica](exemplos/clinica)**: muestra un caso ficticio completo para practicar: el formulario, las 4 puertas, la oferta y el paquete con una calificación de 8 de 8.
- **[Playbook](PLAYBOOK.es.md)**: te guía en 11 pasos desde una carpeta vacía hasta atender a tu primer cliente y te indica qué hacer si algo sale mal.

## El proceso, de principio a fin

| paso | qué hacer | comando | quién |
|---|---|---|---|
| 1 | Calcular tu precio mínimo | `python3 -m kit preco --renda 8000 --custo 1500 --horas 80` | 🧠 tú |
| 2 | Escribir y revisar la oferta de una página | `python3 -m kit oferta minha-oferta.json --conferir` y `--html > oferta.html` | 🧠 tú |
| 3 | Crear un enlace de pago que lleve a tu agenda | en tu plataforma de pagos y en tu calendario | 🧠 tú |
| 4 | Enviar el formulario inicial y la autorización de uso de datos | `python3 -m kit entrada` + `docs/termo-consentimento.md` | 🧠 tú |
| 5 | Detectar qué información falta antes de la reunión | `python3 -m kit entrada --respostas cliente.json` (o `--prompt` para la IA) | ⚙️ kit / 🤖 IA |
| 6 | Revisar las 4 puertas en una reunión de unos 90 min | `python3 -m kit portoes --atracao não --conversao sim --pedido entrega` | 🧠 tú |
| 7 | Preparar el paquete en una hora como máximo | skill `skills/pacote-pos-reuniao` en Claude Code, o `python3 -m kit pacote --prompt …` | 🤖 IA |
| 8 | Revisar el paquete antes de enviarlo | `python3 -m kit pacote --conferir pacote.md` (debe obtener 8/8) | ⚙️ kit |
| 9 | Responder «¿puedes hacerlo por nosotros?» y ofrecer el siguiente paso | `python3 -m kit resposta constroi` | 🧠 tú |
| 10 | Definir por escrito el límite del contrato de evolución continua | `python3 -m kit evolucao --contrato` · `docs/contrato-apoio.md` | 🧠 tú |
| 11 | Enseñar al equipo: ruta de 4 encuentros (terminal y agentes) | `python3 -m kit equipe --lingua es` · `python3 -m kit resposta vende_software --lingua es` | 🧠 tú |

## Empieza en 1 minuto

```bash
git clone https://github.com/inematds/consultoria-evolucao && cd consultoria-evolucao
python3 -m kit portoes exemplos/clinica/portoes.json
python3 -m unittest discover -s tests      # 33 pruebas
```

Salida del primer comando (ejemplo ficticio de una clínica que pidió IA para sus tareas administrativas):

```
1. Atração     Gente suficiente encontra a empresa?                 não  <-- PRIMEIRO QUEBRADO
2. Conversão   Quem encontra diz sim?                               sim
3. Entrega     A empresa entrega sem se afogar?                     sim
4. Retenção    Os clientes voltam, compram de novo ou indicam?      não

Comece por: Atração — conteúdo, presença local, indicação, anúncio com freio.
O cliente pediu Entrega, mas o portão quebrado vem antes. Diga isso com franqueza: é o que gera confiança.
```

## Comandos

| comando | qué hace |
|---|---|
| `portoes` | diagnostica las 4 puertas (atracción, conversión, entrega y retención). Identifica la primera que falla, qué queda para después y los 2 filtros que debes aplicar antes de elegir una herramienta. `--lingua en/es` |
| `preco` | calcula el precio mínimo del diagnóstico según tus ingresos, costos y horas reales |
| `entrada` | genera el formulario inicial (7 preguntas y autorización de uso de datos) en pt/en/es. Con `--respostas`, te dice qué ya sabes y qué falta preguntar |
| `pacote` | ofrece una plantilla del paquete posterior a la reunión y una instrucción para la IA. También califica de 0 a 8 un paquete listo |
| `oferta` | revisa la oferta de una página (si incluye el precio y aclara a quién no va dirigida) y genera Markdown o HTML |
| `resposta` | ofrece frases listas para responder «¿puedes hacerlo por nosotros?» o «¿podemos hablar gratis?», explicar «aquí no hace falta IA» o «primero va la puerta» y cerrar el contrato |
| `evolucao` | explica el ciclo de evolución continua, lo compara con el modelo tradicional, presenta el contrato de apoyo y calcula el valor de reutilizar el trabajo |
| `equipe` | por qué enseñar al equipo en vez de vender software, la comparación y la ruta de 4 encuentros con terminal y agentes; `--lingua en/es` |

## Contenido

| carpeta | qué contiene |
|---|---|
| `kit/` | el programa (Python 3, sin dependencias) |
| `docs/metodo.md` | el método en una página |
| `docs/diagnostico-ambiente.md` | guía para diagnosticar una empresa que ya usa IA (solo leer y hacer un mapa de lo que hay) |
| `docs/termo-consentimento.md` | modelo de autorización para usar los datos del cliente con IA |
| `docs/contrato-apoio.md` | qué incluye y qué excluye el contrato de evolución |
| `skills/pacote-pos-reuniao/` | skill de Claude Code que prepara y revisa el paquete |
| `exemplos/clinica/` | caso ficticio completo (puertas, formulario, oferta y paquete con 8/8) |
| `PLAYBOOK.es.md` | de la carpeta vacía al primer cliente atendido |

## Precauciones

- Usa datos del cliente con IA solo si te autoriza y la herramienta tiene desactivado el entrenamiento con esos datos.
- El caso de la clínica es ficticio. Las cifras del kit salen de tus propios cálculos y no prometen ingresos.
- Los niveles AL1–AL5 de [Futuro 2028](https://inematds.github.io/futuro2028/guia/) (en portugués) describen cómo avanza el cliente desde usar IA hasta tener sistemas que se mantienen solos.

Proyectos y cursos gratuitos: https://inema.club · Licencia MIT.