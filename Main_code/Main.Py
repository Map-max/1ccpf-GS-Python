# ============================================================
# MISSION CONTROL AI
# Missão: Nova Horizon
# Equipe: Equipe Orion
# ============================================================

# --- Informações da missão ---
nome_missao = "Nova Horizon"
nome_equipe = "Equipe Orion"

dados_missao = [
    [24, 92, 88, 96, 90],  # Ciclo 1 - Início da missão
    [27, 80, 72, 94, 85],  # Ciclo 2 - Estabilização dos sistemas
    [31, 65, 58, 91, 70],  # Ciclo 3 - Queda parcial de comunicação
    [36, 42, 38, 87, 55],  # Ciclo 4 - Alerta de energia
    [39, 28, 19, 78, 35],  # Ciclo 5 - Risco operacional
    [34, 55, 32, 82, 50]   # Ciclo 6 - Tentativa de recuperação
]

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional"
]

def analisar_temperatura(valor):
    if valor < 18:
        classificacao = "ATENÇÃO"
        pontuacao = 1
    elif 18 <= valor <= 30:
        classificacao = "NORMAL"
        pontuacao = 0
    elif 30 <= valor <= 35:
        classificacao = "ATENÇÃO"
        pontuacao = 1
    else:
        classificacao = "CRÍTICO"
        pontuacao = 2
    return classificacao, pontuacao

def analisar_comunicacao(valor):
    if valor < 30:
        classificacao = "CRÍTICO"
        pontuacao = 2
    elif 30 <= valor <= 59:
        classificacao = "ATENÇÃO"
        pontuacao = 1
    else:
        classificacao = "NORMAL"
        pontuacao = 0
    return classificacao, pontuacao

def analisar_bateria(valor):
    if valor < 20:
        classificacao = "CRÍTICO"
        pontuacao = 2
    elif 20 <= valor <= 49:
        classificacao = "ATENÇÃO"
        pontuacao = 1
    else:
        classificacao = "NORMAL"
        pontuacao = 0
    return classificacao, pontuacao

def analisar_oxigenio(valor):
    if valor < 80:
        classificacao = "CRÍTICO"
        pontuacao = 2
    elif 80 <= valor <= 89:
        classificacao = "ATENÇÃO"
        pontuacao = 1
    else:
        classificacao = "NORMAL"
        pontuacao = 0
    return classificacao, pontuacao

def analisar_estabilidade(valor):
    if valor < 40:
        classificacao = "CRÍTICO"
        pontuacao = 2
    elif 40 <= valor <= 69:
        classificacao = "ATENÇÃO"
        pontuacao = 1
    else:
        classificacao = "NORMAL"
        pontuacao = 0
    return classificacao, pontuacao

def classificar_ciclo(ciclo):
    temp, p1 = analisar_temperatura(ciclo[0])
    com,  p2 = analisar_comunicacao(ciclo[1])
    bat,  p3 = analisar_bateria(ciclo[2])
    oxi,  p4 = analisar_oxigenio(ciclo[3])
    est,  p5 = analisar_estabilidade(ciclo[4])
    pontuacao_total = p1 + p2 + p3 + p4 + p5
    if pontuacao_total <= 2:
        classificacao = "MISSÃO ESTÁVEL"
    elif 3 <= pontuacao_total <= 5:
        classificacao = "MISSÃO EM ATENÇÃO"
    else:
        classificacao = "MISSÃO CRÍTICA"
    return {
        "Temperatura": temp,
        "Comunicação": com,
        "Bateria": bat,
        "Oxigênio": oxi,
        "Estabilidade": est,
        "Classificação": classificacao,
        "Pontuação Total": pontuacao_total
    }

def analisar_tendencia(pontuacoes):
    primeiro = pontuacoes[0]
    ultimo = pontuacoes[-1]
    if ultimo > primeiro:
        tendencia = "A missão apresentou tendência de piora."
    elif ultimo < primeiro:
        tendencia = "A missão apresentou tendência de melhora."
    else:
        tendencia = "A missão permaneceu estável em relação ao início."
    return tendencia

def identificar_area_mais_afetada(dados_missao):
    funcoes = [analisar_temperatura, analisar_comunicacao,
               analisar_bateria, analisar_oxigenio, analisar_estabilidade]
    totais = [0, 0, 0, 0, 0]
    for ciclo in dados_missao:
        for i in range(len(funcoes)):
            _, pontuacao = funcoes[i](ciclo[i])
            totais[i] += pontuacao
    area_mais_afetada = areas_monitoradas[totais.index(max(totais))]
    return area_mais_afetada, totais

def gerar_recomendacao(resultado):
    recomendacoes = []
    if resultado["Temperatura"] == "CRÍTICO":
        recomendacoes.append("Verificar controle térmico da missão.")
    if resultado["Temperatura"] == "ATENÇÃO":
        recomendacoes.append("Monitorar temperatura e ajustar controle térmico.")
    if resultado["Comunicação"] == "CRÍTICO":
        recomendacoes.append("Tentar restabelecer contato com a base.")
    if resultado["Comunicação"] == "ATENÇÃO":
        recomendacoes.append("Realizar testes de comunicação e verificar antenas.")
    if resultado["Bateria"] == "CRÍTICO":
        recomendacoes.append("Ativar modo de economia de energia.")
    if resultado["Bateria"] == "ATENÇÃO":
        recomendacoes.append("Reduzir consumo de energia e verificar sistema.")
    if resultado["Oxigênio"] == "CRÍTICO":
        recomendacoes.append("Acionar protocolo de suporte à vida.")
    if resultado["Oxigênio"] == "ATENÇÃO":
        recomendacoes.append("Monitorar níveis de oxigênio e verificar suporte.")
    if resultado["Estabilidade"] == "CRÍTICO":
        recomendacoes.append("Reduzir operações não essenciais.")
    if resultado["Estabilidade"] == "ATENÇÃO":
        recomendacoes.append("Monitorar estabilidade e ajustar operações.")
    if len(recomendacoes) == 0:
        recomendacoes.append("Manter operação normal e continuar monitoramento.")
    return recomendacoes

def gerar_relatorio_final():
    print("=" * 60)
    print("MISSION CONTROL AI")
    print("=" * 60)
    print(f"Missão: {nome_missao}")
    print(f"Equipe: {nome_equipe}")
    print(f"Quantidade de ciclos analisados: {len(dados_missao)}")
    print("=" * 60)

    pontuacoes = []

    for i in range(len(dados_missao)):
        print(f"\nCICLO {i + 1}")
        print("-" * 60)
        resultado = classificar_ciclo(dados_missao[i])
        recomendacoes = gerar_recomendacao(resultado)
        pontuacoes.append(resultado["Pontuação Total"])
        print(f"Temperatura:  {dados_missao[i][0]}°C  | {resultado['Temperatura']}")
        print(f"Comunicação:  {dados_missao[i][1]}%   | {resultado['Comunicação']}")
        print(f"Bateria:      {dados_missao[i][2]}%   | {resultado['Bateria']}")
        print(f"Oxigênio:     {dados_missao[i][3]}%   | {resultado['Oxigênio']}")
        print(f"Estabilidade: {dados_missao[i][4]}%   | {resultado['Estabilidade']}")
        print(f"\nPontuação de risco do ciclo: {resultado['Pontuação Total']}")
        print(f"Classificação do ciclo: {resultado['Classificação']}")
        print("Recomendações:")
        for rec in recomendacoes:
            print(f"  - {rec}")

    # Cálculos para o relatório final
    area_mais_afetada, totais = identificar_area_mais_afetada(dados_missao)
    tendencia = analisar_tendencia(pontuacoes)
    risco_medio = sum(pontuacoes) / len(pontuacoes)
    ciclo_critico = pontuacoes.index(max(pontuacoes)) + 1

    print("\n" + "=" * 60)
    print("RELATÓRIO FINAL DA MISSÃO")
    print("=" * 60)
    print(f"Missão: {nome_missao}")
    print(f"Equipe: {nome_equipe}")
    print(f"\nMédia de temperatura: {sum([c[0] for c in dados_missao]) / len(dados_missao):.2f}°C")
    print(f"Média de comunicação: {sum([c[1] for c in dados_missao]) / len(dados_missao):.2f}%")
    print(f"Média de bateria: {sum([c[2] for c in dados_missao]) / len(dados_missao):.2f}%")
    print(f"Média de oxigênio: {sum([c[3] for c in dados_missao]) / len(dados_missao):.2f}%")
    print(f"Média de estabilidade: {sum([c[4] for c in dados_missao]) / len(dados_missao):.2f}%")
    print(f"\nCiclo mais crítico: Ciclo {ciclo_critico}")
    print(f"Maior pontuação de risco: {max(pontuacoes)}")
    print(f"Risco médio da missão: {risco_medio:.2f}")
    print(f"\nTendência da missão: {tendencia}")
    print(f"\nÁrea mais afetada: {area_mais_afetada}")
    print(f"\nPontuação acumulada por área:")
    for i in range(len(areas_monitoradas)):
        print(f"  {areas_monitoradas[i]}: {totais[i]} pontos")

    if risco_medio <= 2:
        classificacao_final = "MISSÃO ESTÁVEL"
        conclusao = "A missão transcorreu de forma estável. Continuar monitoramento de rotina."
    elif risco_medio <= 5:
        classificacao_final = "MISSÃO EM ATENÇÃO"
        conclusao = "A missão apresenta riscos moderados. Implementar medidas de mitigação."
    else:
        classificacao_final = "MISSÃO CRÍTICA"
        conclusao = "A missão enfrenta riscos elevados. Tomar ações imediatas para garantir a segurança da equipe."

    print(f"\nClassificação final da missão: {classificacao_final}")
    print(f"\nConclusão: {conclusao}")

gerar_relatorio_final()