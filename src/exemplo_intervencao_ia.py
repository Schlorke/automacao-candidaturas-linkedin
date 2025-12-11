"""
📋 EXEMPLO DE COMO A IA DEVE INTERVIR
Este é um exemplo de código que a IA deve executar quando o script solicitar ajuda visual

NÃO EXECUTE ESTE ARQUIVO DIRETAMENTE
Este é apenas um exemplo/referência para a IA
"""

import json
import os

# ============================================================================
# EXEMPLO 1: Quando o script solicita ajuda para encontrar botão
# ============================================================================


def exemplo_encontrar_botao_candidatura():
    """
    Quando o contexto indica "encontrar_botao_candidatura"
    """

    # 1. Ler contexto
    with open("data/contexto_ajuda_visual.json", encoding="utf-8") as f:
        contexto = json.load(f)

    url = contexto["url"]
    print(f"📍 Navegando para: {url}")

    # 2. Navegar (usando browser tools MCP)
    # mcp_cursor-ide-browser_browser_navigate(url=url)

    # 3. Capturar snapshot
    # snapshot = mcp_cursor-ide-browser_browser_snapshot()
    # snapshot contém todos os elementos da página com refs

    # 4. Procurar botão no snapshot
    # Procurar por texto: "Candidatura Simplificada", "Candidatar-se", "Aplicar"
    # Encontrar o ref do elemento no snapshot

    # 5. Clicar no botão
    # mcp_cursor-ide-browser_browser_click(
    #     element="Botão Candidatura Simplificada",
    #     ref="ref_do_botao_encontrado_no_snapshot"
    # )

    # 6. Aguardar e verificar
    # time.sleep(3)
    # novo_snapshot = mcp_cursor-ide-browser_browser_snapshot()
    # Verificar se formulário apareceu ou candidatura foi concluída

    print("✅ Botão clicado com sucesso!")


# ============================================================================
# EXEMPLO 2: Quando precisa preencher formulário
# ============================================================================


def exemplo_preencher_formulario():
    """
    Quando o contexto indica "preencher_formulario"
    """

    # 1. Ler contexto e dados do currículo
    # Exemplo de código (comentado para não gerar erro de variável não usada):
    # with open("data/contexto_ajuda_visual.json", encoding="utf-8") as f:
    #     contexto = json.load(f)
    #     dados = contexto["dados_curriculo"]
    #     email = dados["email"]
    #     nome = dados["nome"]
    #     telefone = dados.get("telefone", "")

    # 2. Capturar snapshot da página atual
    # snapshot = mcp_cursor-ide-browser_browser_snapshot()

    # 3. Identificar campos no snapshot
    # Procurar por:
    # - Campo de email (input type="email" ou placeholder contém "email")
    # - Campo de nome (input name contém "name" ou "nome")
    # - Campo de telefone (input type="tel" ou placeholder contém "phone")

    # 4. Preencher cada campo
    # mcp_cursor-ide-browser_browser_type(
    #     element="Campo de email",
    #     ref="ref_do_campo_email",
    #     text=email
    # )

    # mcp_cursor-ide-browser_browser_type(
    #     element="Campo de nome",
    #     ref="ref_do_campo_nome",
    #     text=nome
    # )

    # if telefone:
    #     mcp_cursor-ide-browser_browser_type(
    #         element="Campo de telefone",
    #         ref="ref_do_campo_telefone",
    #         text=telefone
    #     )

    # 5. Procurar botão "Próximo" ou "Enviar"
    # novo_snapshot = mcp_cursor-ide-browser_browser_snapshot()
    # Encontrar botão no snapshot

    # 6. Clicar no botão
    # mcp_cursor-ide-browser_browser_click(
    #     element="Botão Próximo/Enviar",
    #     ref="ref_do_botao"
    # )

    print("✅ Formulário preenchido e submetido!")


# ============================================================================
# EXEMPLO 3: Fluxo completo de intervenção
# ============================================================================


def exemplo_fluxo_completo():
    """
    Exemplo de fluxo completo quando o script solicita ajuda
    """

    print("🤖 IA ASSUMINDO CONTROLE VISUAL")
    print("=" * 80)

    # 1. Verificar se existe contexto
    if not os.path.exists("data/contexto_ajuda_visual.json"):
        print("❌ Nenhum contexto de ajuda encontrado")
        return

    # 2. Ler contexto
    with open("data/contexto_ajuda_visual.json", encoding="utf-8") as f:
        contexto = json.load(f)

    acao = contexto["contexto"]["acao"]
    url = contexto["url"]

    print(f"📋 Ação necessária: {acao}")
    print(f"📍 URL: {url}")

    # 3. Navegar para URL
    print("\n1️⃣ Navegando para a página...")
    # mcp_cursor-ide-browser_browser_navigate(url=url)
    # time.sleep(2)

    # 4. Capturar snapshot inicial
    print("2️⃣ Capturando snapshot da página...")
    # snapshot = mcp_cursor-ide-browser_browser_snapshot()

    # 5. Processar baseado na ação
    if acao == "encontrar_botao_candidatura":
        print("3️⃣ Procurando botão de candidatura...")
        # Procurar botão no snapshot
        # Clicar no botão

    elif acao == "preencher_formulario":
        print("3️⃣ Preenchendo formulário...")
        # Identificar campos
        # Preencher campos
        # Clicar em "Próximo" ou "Enviar"

    elif acao == "encontrar_botao_submit":
        print("3️⃣ Procurando botão de submit...")
        # Procurar botão no snapshot
        # Clicar no botão

    # 6. Verificar resultado
    print("4️⃣ Verificando resultado...")
    # novo_snapshot = mcp_cursor-ide-browser_browser_snapshot()
    # Verificar se ação foi concluída

    # 7. Marcar como concluído
    print("5️⃣ Marcando como concluído...")
    with open("data/ajuda_visual_concluida.json", "w", encoding="utf-8") as f:
        json.dump(
            {"concluido": True, "timestamp": "2025-12-11T12:00:00", "acao": acao}, f, indent=2
        )

    print("\n✅ Intervenção visual concluída!")
    print("💡 Pressione Enter no terminal Python para continuar...")


# ============================================================================
# NOTAS IMPORTANTES PARA A IA
# ============================================================================

"""
QUANDO O SCRIPT PYTHON SOLICITAR AJUDA:

1. ✅ Ler contexto_ajuda_visual.json
2. ✅ Identificar ação necessária
3. ✅ Navegar para URL usando browser_navigate()
4. ✅ Capturar snapshot usando browser_snapshot()
5. ✅ Analisar snapshot para encontrar elementos
6. ✅ Interagir usando browser_click() e browser_type()
7. ✅ Verificar resultado com novo snapshot
8. ✅ Marcar como concluído
9. ✅ Pressionar Enter no terminal Python

DADOS DO CURRÍCULO DISPONÍVEIS:
- nome: "Harry Schlorke"
- email: "ti@harryschlorke.com"
- telefone: (se disponível no PDF)
- localizacao: "Porto Alegre, RS"
- tecnologias: ["React", "Next.js", ...]
- portfolio: "harryschlorke.com"
- github: "github.com/Schlorke"

BOTÕES COMUNS A PROCURAR:
- "Candidatura Simplificada"
- "Candidatar-se"
- "Aplicar"
- "Enviar"
- "Submeter"
- "Finalizar"
- "Próximo"
- "Submit" (inglês)
- "Apply" (inglês)

CAMPOS COMUNS A PREENCHER:
- Email (input type="email")
- Nome (input name contém "name")
- Telefone (input type="tel")
- Localização (input placeholder contém "location")
"""

if __name__ == "__main__":
    print("⚠️ Este é apenas um arquivo de exemplo/referência")
    print("⚠️ Não execute diretamente - use como referência para a IA")
    print("\n📚 Leia o código para entender como a IA deve intervir")
