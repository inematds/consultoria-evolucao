# Exemplo: clínica de fisioterapia (fictícia)

Caso inventado para treinar o kit. Nenhum dado é de cliente real; o preço da oferta (R$ 475) é o piso do exemplo `python3 -m kit preco --renda 8000 --custo 1500 --horas 80`,
use o seu (`python3 -m kit preco`).

```bash
python3 -m kit portoes exemplos/clinica/portoes.json          # pediu Entrega, o quebrado é Atração
python3 -m kit entrada --respostas exemplos/clinica/entrada.json   # o que perguntar na reunião
python3 -m kit oferta exemplos/clinica/oferta.json --conferir
python3 -m kit pacote --conferir exemplos/clinica/pacote.md     # nota 8/8
```
