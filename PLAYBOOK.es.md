# PLAYBOOK — de una carpeta vacía a atender a tu primer cliente

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

Guía (qué es y por qué): https://inematds.github.io/consultoria-evolucao/guia/es/ · Kit: este repositorio.

## 1. Lo que vas a construir

Una carpeta de trabajo para tu consultoría, desde el primer contacto hasta la entrega del plan. Incluye tu oferta de una página con el precio, el formulario inicial, el diagnóstico de las 4 puertas, el paquete posterior a la reunión con 8 puntos verificados y el contrato de evolución con un límite por escrito. Cobras por el diagnóstico desde el inicio, entregas el plan en un máximo de 1 hora y le enseñas al equipo del cliente a hacerse cargo. Así evitas construir todo por tu cuenta y tener que estar siempre disponible.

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

## 2. Antes de empezar

| elemento | versión / detalle |
|---|---|
| Python | Python 3, sin bibliotecas adicionales (probado con 3.12.3 en Linux, 19/12/2026) |
| git | cualquier versión reciente |
| Claude Code o Codex | opcional, solo para preparar el paquete con IA (usa tu suscripción) |
| enlace de pago + agenda en línea | cualquier servicio que permita elegir el horario después de pagar |
| costo del kit | cero (licencia MIT) |

Solo puedes usar los datos del cliente en una IA con su autorización y con el entrenamiento desactivado. Esa opción impide que el proveedor de la IA use los datos para entrenar el modelo.

## 3. La estructura final de carpetas

```
~/consultoria/
├── consultoria-evolucao/          # el kit (clonado en el paso 1)
│   ├── kit/                       # el programa: portoes, preco, entrada, pacote, oferta, resposta, evolucao, equipe
│   ├── docs/                      # método, diagnóstico del entorno, consentimiento para el uso de datos, contrato de apoyo
│   ├── skills/pacote-pos-reuniao/ # rutina de Claude Code que prepara y verifica el paquete
│   ├── exemplos/clinica/          # caso ficticio completo para practicar
│   └── tests/                     # 33 pruebas
├── minha-oferta.json              # tu oferta (paso 3)
├── oferta.html                    # la página de la oferta, generada por el kit (paso 3)
└── clientes/
    └── <cliente>/
        ├── entrada.json           # respuestas del formulario (paso 5)
        ├── portoes.json           # lo que marcaste en la reunión (paso 7)
        ├── transcricao.txt        # transcripción de la reunión grabada (paso 7)
        └── pacote.md              # el paquete entregado (paso 8)
```

## 4. Pasos

### Paso 1 — Descargar el kit y ejecutar las pruebas
- **Objetivo.** Tener el kit funcionando en tu computadora.
- **Quién lo hace.** 🧠 Tú (o 🤖 la IA, con tu permiso).
```bash
mkdir -p ~/consultoria && cd ~/consultoria
git clone https://github.com/inematds/consultoria-evolucao
cd consultoria-evolucao && python3 -m unittest discover -s tests
```
- **Verificación.** `python3 -m unittest discover -s tests` → `Ran 33 tests … OK`.

### Paso 2 — Calcular tu precio mínimo
- **Objetivo.** Saber cuánto debes cobrar como mínimo por un diagnóstico con TUS números.
- **Quién lo hace.** 🧠 Tú.
```bash
python3 -m kit preco --renda 8000 --custo 1500 --horas 80
```
- **Verificación.** El último cálculo se ve así. Cambia los números de ejemplo por los tuyos.
```
= PISO DO DIAGNÓSTICO: R$ 475,00
```
Puedes cobrar por encima de ese mínimo. Usa `--horas-diagnostico` si tu diagnóstico toma más o menos de 4 horas.

### Paso 3 — Escribir la oferta de una página
- **Objetivo.** Una página que explique qué es, qué incluye, para quién es, para quién no es y cuánto cuesta.
- **Quién lo hace.** 🧠 Tú, o 🤖 la IA con la instrucción de abajo.
```bash
cd ~/consultoria
cp consultoria-evolucao/exemplos/clinica/oferta.json minha-oferta.json   # plantilla: edita los textos y el precio
cd consultoria-evolucao
python3 -m kit oferta ../minha-oferta.json --conferir
python3 -m kit oferta ../minha-oferta.json --html > ../oferta.html
```
El archivo `minha-oferta.json` contiene los campos `titulo`, `duracao_min`, `moeda`, `preco`, `entrega` (lista), `para_quem` (lista), `nao_para_quem` (lista) y `link_pagamento`.

Instrucción para Claude Code/Codex
```
Abre ~/consultoria/minha-oferta.json. Reescribe los textos para mi público: <describe a quién atiendes>.
Usa el precio <tu mínimo o uno mayor>. Mantén al menos 2 elementos en la lista "nao_para_quem".
No inventes resultados ni prometas ingresos. Luego ejecuta, dentro de consultoria-evolucao, "python3 -m kit oferta
../minha-oferta.json --conferir" y corrige lo necesario hasta que aparezca "oferta ok".
```
- **Verificación.** `python3 -m kit oferta ../minha-oferta.json --conferir` → `oferta ok`.

### Paso 4 — Conectar el pago con la agenda
- **Objetivo.** Quien paga pasa directo a elegir el horario. Evita las charlas gratis para «sacar ideas».
- **Quién lo hace.** 🧠 Tú, desde tu servicio de pago y tu calendario.
- Escribe las reglas en la página de la agenda. Para cambiar el horario, hay que avisar con 24 h de anticipación. La reunión se graba.
- Pon el enlace en el campo `link_pagamento` y vuelve a generar `oferta.html` (paso 3).
- **Verificación.** Haz un pago de prueba (o usa el modo de prueba del servicio) y comprueba que llegas a la agenda.

### Paso 5 — Enviar el formulario y el consentimiento para el uso de datos
- **Objetivo.** Llegar a la reunión con la información básica y la autorización para usar IA.
- **Quién lo hace.** 🧠 Tú.
```bash
python3 -m kit entrada               # las 7 preguntas y la autorización (usa --lingua en o es si lo necesitas)
```
Envía también la plantilla `docs/termo-consentimento.md` (en portugués). Adáptala con la persona que se encarga de los asuntos legales. Guarda las respuestas en `~/consultoria/clientes/<cliente>/entrada.json`, con las claves `vende`, `ferramentas`, `horas`, `clientes`, `medo`, `tentou` y `objetivo` (consulta `exemplos/clinica/entrada.json`).
- **Verificación.** La salida de `python3 -m kit entrada` empieza con `# Antes da nossa reunião` y termina con la línea de autorización.

### Paso 6 — Detectar qué falta antes de la reunión
- **Objetivo.** Saber qué preguntar.
- **Quién lo hace.** ⚙️ El kit (o 🤖 la IA con `--prompt`).
```bash
python3 -m kit entrada --respostas ../clientes/<cliente>/entrada.json
```
- **Verificación con el ejemplo.** `python3 -m kit entrada --respostas exemplos/clinica/entrada.json` muestra dos listas, `JÁ SABEMOS` y `PERGUNTAR NA REUNIÃO`. Para la clínica ficticia, falta preguntar por `clientes` y `tentou`.

### Paso 7 — Reunión de unos 90 minutos con las 4 puertas
- **Objetivo.** Encontrar la primera puerta que falla en este orden: Atracción → Conversión → Entrega → Retención.
- **Quién lo hace.** 🧠 Tú diriges la reunión. ⚙️ El kit decide el orden.
- Antes de usar cualquier herramienta, hazte dos preguntas. ¿Es un problema que realmente requiere IA? ¿Cómo genera ingresos o ahorra dinero? Responde en una frase.
```bash
python3 -m kit portoes --atracao não --conversao sim --entrega sim --retencao não --pedido entrega
# o guarda los datos en ../clientes/<cliente>/portoes.json y ejecuta:
python3 -m kit portoes ../clientes/<cliente>/portoes.json
```
Guarda la transcripción de la grabación en `../clientes/<cliente>/transcricao.txt`.
- **Verificación con el ejemplo ficticio.** `python3 -m kit portoes exemplos/clinica/portoes.json` →
  `1. Atração … não  <-- PRIMEIRO QUEBRADO` y `Comece por: Atração`.

### Paso 8 — Entregar el paquete en un máximo de 1 hora
- **Objetivo.** Entregar un plan que el cliente pueda seguir sin que estés presente.
- **Quién lo hace.** 🤖 La IA lo prepara. ⚙️ El kit lo verifica.
- Con Claude Code, copia `skills/pacote-pos-reuniao/` a la carpeta de skills de tu proyecto (`.claude/skills/`) y usa esta instrucción.
```
Usa la skill pacote-pos-reuniao con ../clientes/<cliente>/entrada.json y ../clientes/<cliente>/transcricao.txt.
El cliente autorizó el uso de IA con el entrenamiento desactivado. Guarda el resultado en ../clientes/<cliente>/pacote.md.
```
- Con otra IA, genera la instrucción y pégala allí.
```bash
python3 -m kit pacote --prompt --entrada ../clientes/<cliente>/entrada.json --transcricao ../clientes/<cliente>/transcricao.txt
python3 -m kit pacote --cliente "<nome do cliente>"     # plantilla en blanco, si quieres escribir el paquete a mano
```
- **Verificación.** `python3 -m kit pacote --conferir ../clientes/<cliente>/pacote.md` → `nota 8/8`. Con el ejemplo, `python3 -m kit pacote --conferir exemplos/clinica/pacote.md` → `nota 8/8`.

### Paso 9 — Responder «¿Puedes construirlo para nosotros?» y ofrecer el siguiente paso
- **Quién lo hace.** 🧠 Tú.
```bash
python3 -m kit resposta              # todas las respuestas listas para usar
python3 -m kit resposta constroi     # la respuesta a «¿Puedes construirlo para nosotros?»
```
- **Siguiente paso.** Ofrece capacitación individual, capacitación para el equipo o asesoría mensual. Si el desarrollo requiere mucho trabajo, recomienda a alguien que pueda hacerlo.
- **Verificación.** `python3 -m kit resposta constroi` → `→ Posso construir, mas aí toda vez que algo mudar você vai depender de mim. …`

### Paso 10 — Contrato de evolución con un límite por escrito
- **Quién lo hace.** 🧠 Tú.
```bash
python3 -m kit evolucao --contrato          # qué incluye y qué queda fuera
python3 -m kit evolucao --comparar          # tradicional × evolución continua
python3 -m kit evolucao --reuso 40 20 4     # ejemplo hipotético: usa tus propios números
```
Usa `docs/contrato-apoio.md` (en portugués) como base. Sin un límite por escrito, terminas haciendo de soporte técnico para las empresas.
- **Verificación.** `python3 -m kit evolucao --contrato` → `O contrato de apoio INCLUI:` … `NÃO INCLUI (escreva no contrato):`.

### Paso 11 — Enseñar al equipo: la ruta de 4 encuentros
- **Quién lo hace:** 🧠 tú, con quienes hacen el trabajo en la empresa (en vez de con el área de TI).
```bash
python3 -m kit equipe --lingua es          # por qué no vender software, software × equipo y la ruta
python3 -m kit resposta vende_software     # la respuesta a "¿por qué no vendes un sistema listo para usar?"
```
Hoy, con IA, el software se crea y se copia en días; lo que nadie puede copiar es a un equipo que conoce su flujo de trabajo y sabe usar IA.
En los 4 encuentros, la persona instala un agente de terminal (Claude Code o Codex), describe el flujo en un archivo que
el agente lee, realiza la primera tarea y comprueba el resultado con un caso real. También aprende a pedirle al agente que lea el error cuando algo falla.
Puedes atender a más empresas aplicando el mismo método.
- **Verificación:** `python3 -m kit equipe --lingua es` → `LA RUTA DEL EQUIPO (4 encuentros)` con 4 puntos, el primero de los cuales menciona `Claude Code o Codex`.

## 5. Agenda y seguimiento

El kit se ejecuta manualmente cada vez que atiendes a un cliente. Lleva un registro de lo siguiente.

- Una carpeta por cliente en `~/consultoria/clientes/`, con un `pacote.md` que haya pasado la verificación con 8/8.
- La fecha de la reunión y la hora de envío del paquete. La meta es enviarlo dentro de la hora siguiente a la reunión.
- Si tienes un contrato de evolución, la reunión mensual en tu agenda.

## 6. Si algo sale mal

| síntoma | causa | solución |
|---|---|---|
| `oferta` indica que falta el precio o la sección «para quién no es» | campo vacío en el JSON | completa `preco` y agrega al menos un elemento en `nao_para_quem` (el kit muestra `ERRO  falta …`) |
| `pacote --conferir` da menos de 8/8 | falta una sección o hay un cálculo sin un supuesto explícito | el kit indica qué punto falta. Pídele a la IA que complete solo ese punto |
| la IA escribe una cifra que el cliente no dio | la instrucción no incluye la regla sobre los supuestos | usa `pacote --prompt`, que ya indica que toda cifra sin fuente debe marcarse como un supuesto |
| `python3: command not found` | Python no está instalado | instala Python 3 (la IA puede hacerlo con tu permiso) |
| el cliente no autorizó el uso de IA | — | prepara el paquete a mano con `pacote --cliente` y verifícalo con `--conferir` |

## 7. Siguientes pasos

- Practica el método con la clínica ficticia (`exemplos/clinica/`) y luego con una empresa que conozcas.
- Si la empresa ya implementó IA, usa la guía `docs/diagnostico-ambiente.md` (en portugués). En este paso, solo revisa y registra lo que hay. Las correcciones vienen después.
- Para atender en inglés o español, usa `--lingua en|es` en `portoes`, `entrada` y `resposta`.
- Acompaña al cliente paso a paso. Empieza por usar IA, luego pasa a construir y orquestar agentes, después a operar sistemas autónomos y, por último, a usar sistemas que se perfeccionan ([Futuro 2028](https://inematds.github.io/futuro2028/guia/)).