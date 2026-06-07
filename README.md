# 🚀 Mission Control AI

Sistema inteligente de monitoramento de missão espacial desenvolvido em Python.
O programa analisa ciclos de monitoramento, gera alertas automáticos e apresenta um relatório final com a situação da operação.

---

## 📋 Informações da Missão

| Campo        | Informação         |
|--------------|--------------------|
| Missão       | Nova Horizon       |
| Equipe       | Equipe Orion       |
| Integrante   | Matheus Anciães Patelli |
| RM           | 567261             |

---

## ▶️ Como executar

1. Certifique-se de ter o Python instalado (versão 3.x)
2. Clone o repositório:
   ```
   git clone https://github.com/Map-max/mission-control-ai
   ```
3. Execute o programa:
   ```
   python mission_control.py
   ```

---

## 🛰️ Como o sistema funciona

O sistema monitora **6 ciclos** de missão, analisando 5 parâmetros em cada ciclo:

- Temperatura interna (°C)
- Comunicação com a base (%)
- Sistema de energia / Bateria (%)
- Suporte de oxigênio (%)
- Estabilidade operacional (%)

Para cada parâmetro é gerada uma classificação e uma pontuação de risco. Ao final, o sistema exibe um relatório completo da missão.

---

## 🚨 Regras de alerta

| Parâmetro     | NORMAL            | ATENÇÃO                        | CRÍTICO         |
|---------------|-------------------|--------------------------------|-----------------|
| Temperatura   | 18°C a 30°C       | < 18°C ou entre 30°C e 35°C   | > 35°C          |
| Comunicação   | 60% ou mais       | 30% a 59%                      | < 30%           |
| Bateria       | 50% ou mais       | 20% a 49%                      | < 20%           |
| Oxigênio      | 90% ou mais       | 80% a 89%                      | < 80%           |
| Estabilidade  | 70% ou mais       | 40% a 69%                      | < 40%           |

---

## 📊 Pontuação de risco

| Classificação | Pontuação |
|---------------|-----------|
| NORMAL        | 0 pontos  |
| ATENÇÃO       | 1 ponto   |
| CRÍTICO       | 2 pontos  |

| Pontuação total | Classificação do ciclo |
|-----------------|------------------------|
| 0 a 2 pontos    | MISSÃO ESTÁVEL         |
| 3 a 5 pontos    | MISSÃO EM ATENÇÃO      |
| 6 a 10 pontos   | MISSÃO CRÍTICA         |

---

## 🏫 Instituição

FIAP — Global Solution 2026/1
Disciplina: Pensamento Computacional e Automação com Python
Turma: 1CCPF
