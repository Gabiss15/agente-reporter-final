import json

def def_reporter_agent():
    def reporter_agent(state):
        print("\n>>> Geração do relatório técnico")
        
        ultima_mensagem = state["messages"][-1]
        dados_estruturados = {}
        
        try:
            dados_estruturados = json.loads(ultima_mensagem["content"])
        except Exception:
            dados_estruturados = {}
        
        nome_sistema = dados_estruturados.get("nome_sistema", "Gêmeo Digital Analisado")
        entradas = dados_estruturados.get("entradas", [])
        saidas = dados_estruturados.get("saidas", [])
        restricoes = dados_estruturados.get("restricoes", [])
        comportamentos = dados_estruturados.get("comportamentos", [])

        report = f"""# Relatório Técnico

# Sistema

{nome_sistema}

## Entradas

"""
        for item in entradas:
            report += f"- {item}\n"

        report += "\n## Saídas\n\n"
        for item in saidas:
            report += f"- {item}\n"

        report += "\n## Restrições\n\n"
        for item in restricoes:
            report += f"- {item}\n"

        report += "\n## Comportamentos Esperados\n\n"
        for item in comportamentos:
            report += f"- {item}\n"

        # Gravando o arquivo na sua pasta
        try:
            with open("relatorio.md", "w", encoding="utf-8") as file:
                file.write(report)
            print("O Arquivo 'relatorio.md' gerado na pasta.")
        except IOError as e:
            print(f"Erro ao salvar o arquivo: {e}")

        return {"messages": [{"role": "assistant", "content": "Finalizado"}]}

    return reporter_agent

#Dados simulados 
if __name__ == "__main__":
    dados_da_sua_amiga = {
        "nome_sistema": "Monitor de Saúde Mental (Kaggle)",
        "entradas": ["Frequência Cardíaca", "Nível de Ansiedade (Sensor)", "Localização"],
        "saidas": ["Próximo Passo Inferido", "Alertas de Estresse"],
        "restricoes": ["Falta de dados no histórico", "Desconexão do wearable"],
        "comportamentos": ["Mapeamento do ID 173 para estado focado"]
    }

    estado_ficticio = {
        "messages": [
            {"role": "assistant", "content": json.dumps(dados_da_sua_amiga, ensure_ascii=False)}
        ]
    }

    rodar_meu_agente = def_reporter_agent()
    rodar_meu_agente(estado_ficticio)