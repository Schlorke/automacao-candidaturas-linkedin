"""
🤖 ASSISTENTE VISUAL PARA AUTOMAÇÃO DE CANDIDATURAS
Este script é executado pela IA quando o Selenium precisa de ajuda visual

FUNCIONAMENTO:
1. Lê o arquivo contexto_ajuda_visual.json criado pelo script Python
2. Navega para a URL usando browser tools
3. Usa visão computacional (snapshot) para identificar elementos
4. Clica nos botões necessários
5. Preenche formulários com dados do currículo
6. Marca como concluído
"""

import json
import os
from datetime import datetime


class AssistenteVisualIA:
    """Assistente visual que usa browser tools para intervir quando Selenium falha"""

    def __init__(self):
        self.contexto_file = "data/contexto_ajuda_visual.json"
        self.contexto = None
        self.dados_curriculo = None

    def carregar_contexto(self) -> bool:
        """Carrega contexto do arquivo JSON"""
        if not os.path.exists(self.contexto_file):
            print(f"❌ Arquivo de contexto não encontrado: {self.contexto_file}")
            return False

        try:
            with open(self.contexto_file, encoding="utf-8") as f:
                self.contexto = json.load(f)

            self.dados_curriculo = self.contexto.get("dados_curriculo", {})
            print(
                f"✅ Contexto carregado: {self.contexto.get('contexto', {}).get('acao', 'desconhecida')}"
            )
            return True
        except Exception as e:
            print(f"❌ Erro ao carregar contexto: {e}")
            return False

    def processar_ajuda_visual(self):
        """
        Processa a ajuda visual baseado no contexto

        NOTA: Esta função deve ser chamada pela IA usando browser tools:
        - mcp_cursor-ide-browser_browser_navigate() para navegar
        - mcp_cursor-ide-browser_browser_snapshot() para ver a página
        - mcp_cursor-ide-browser_browser_click() para clicar
        - mcp_cursor-ide-browser_browser_type() para preencher campos
        """

        if not self.carregar_contexto():
            return False

        acao = self.contexto.get("contexto", {}).get("acao", "")
        url = self.contexto.get("url", "")

        print(f"\n🔍 Processando ação: {acao}")
        print(f"📍 URL: {url}")

        instrucoes = {
            "encontrar_botao_candidatura": self._instrucoes_botao_candidatura,
            "encontrar_botao_submit": self._instrucoes_botao_submit,
            "preencher_formulario": self._instrucoes_preencher_formulario,
            "erro_selenium": self._instrucoes_erro_selenium,
        }

        if acao in instrucoes:
            return instrucoes[acao]()
        else:
            print(f"⚠️ Ação desconhecida: {acao}")
            return self._instrucoes_genericas()

    def _instrucoes_botao_candidatura(self) -> bool:
        """Instruções para encontrar e clicar no botão de candidatura"""
        print("\n📋 INSTRUÇÕES PARA IA:")
        print("=" * 80)
        print("1. Navegue para a URL usando browser_navigate()")
        print("2. Capture snapshot da página usando browser_snapshot()")
        print("3. Procure por botões com texto:")
        print("   - 'Candidatura Simplificada'")
        print("   - 'Candidatar-se'")
        print("   - 'Aplicar'")
        print("   - 'Easy Apply' (se em inglês)")
        print("4. Identifique o botão no snapshot")
        print("5. Clique no botão usando browser_click() com o ref correto")
        print("6. Aguarde 2-3 segundos para o formulário carregar")
        print("=" * 80)
        return True

    def _instrucoes_botao_submit(self) -> bool:
        """Instruções para encontrar e clicar no botão de submit"""
        print("\n📋 INSTRUÇÕES PARA IA:")
        print("=" * 80)
        print("1. Capture snapshot da página atual usando browser_snapshot()")
        print("2. Procure por botões com texto:")
        print("   - 'Enviar'")
        print("   - 'Submeter'")
        print("   - 'Finalizar'")
        print("   - 'Próximo'")
        print("   - 'Submit' (se em inglês)")
        print("3. Identifique o botão no snapshot")
        print("4. Clique no botão usando browser_click()")
        print("5. Verifique se a candidatura foi concluída")
        print("=" * 80)
        return True

    def _instrucoes_preencher_formulario(self) -> bool:
        """Instruções para preencher formulário"""
        print("\n📋 INSTRUÇÕES PARA IA:")
        print("=" * 80)
        print("1. Capture snapshot da página usando browser_snapshot()")
        print("2. Identifique campos do formulário:")
        print("   - Email: " + self.dados_curriculo.get("email", ""))
        print("   - Nome: " + self.dados_curriculo.get("nome", ""))
        print("   - Telefone: " + self.dados_curriculo.get("telefone", "(preencher se disponível)"))
        print("3. Para cada campo:")
        print("   - Use browser_type() para preencher")
        print("   - Use o ref do elemento do snapshot")
        print("4. Após preencher, procure botão 'Próximo' ou 'Enviar'")
        print("5. Clique no botão para continuar")
        print("=" * 80)
        return True

    def _instrucoes_erro_selenium(self) -> bool:
        """Instruções para quando há erro no Selenium"""
        print("\n📋 INSTRUÇÕES PARA IA:")
        print("=" * 80)
        print("1. Navegue para a URL usando browser_navigate()")
        print("2. Capture snapshot para ver o estado da página")
        print("3. Identifique o problema:")
        print("   - Botão não visível?")
        print("   - Formulário complexo?")
        print("   - CAPTCHA ou verificação?")
        print("4. Tente interagir com a página:")
        print("   - Role a página se necessário")
        print("   - Clique em elementos que possam revelar o botão")
        print("   - Preencha formulários manualmente")
        print("5. Complete a candidatura")
        print("=" * 80)
        return True

    def _instrucoes_genericas(self) -> bool:
        """Instruções genéricas"""
        print("\n📋 INSTRUÇÕES PARA IA:")
        print("=" * 80)
        print("1. Navegue para a URL fornecida")
        print("2. Capture snapshot da página")
        print("3. Analise o que precisa ser feito")
        print("4. Use browser tools para interagir")
        print("5. Complete a ação necessária")
        print("=" * 80)
        return True

    def marcar_concluido(self):
        """Marca a intervenção como concluída"""
        try:
            with open("data/ajuda_visual_concluida.json", "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "concluido": True,
                        "timestamp": datetime.now().isoformat(),
                        "contexto_original": self.contexto,
                    },
                    f,
                    ensure_ascii=False,
                    indent=2,
                )
            print("✅ Intervenção marcada como concluída")
        except Exception as e:
            print(f"⚠️ Erro ao marcar como concluído: {e}")


if __name__ == "__main__":
    assistente = AssistenteVisualIA()
    assistente.processar_ajuda_visual()
