"""
🤖 AUTOMAÇÃO COMPLETA DE CANDIDATURAS LINKEDIN COM SELENIUM
Execute este script para candidatar-se automaticamente nas vagas remotas

REQUISITOS:
1. pip install selenium webdriver-manager
2. Ter o Chrome instalado
3. Estar logado no LinkedIn no navegador

USO:
python automacao_selenium_linkedin.py
"""

import json
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


class AutomacaoLinkedIn:
    def __init__(self):
        chrome_options = Options()
        # Manter o navegador aberto para você ver o que está acontecendo
        chrome_options.add_experimental_option("detach", True)
        chrome_options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), options=chrome_options
        )
        self.wait = WebDriverWait(self.driver, 10)
        self.vagas_candidatadas = []

    def candidatar_vaga(self, url_vaga, nome_vaga, empresa):
        """Candidata-se a uma vaga específica"""
        try:
            print(f"\n🎯 Candidatando para: {nome_vaga} - {empresa}")
            self.driver.get(url_vaga)
            time.sleep(3)

            # Tentar encontrar botão "Candidatura Simplificada" ou "Candidatar-se"
            try:
                # Procurar por diferentes variações do botão
                botoes_candidatura = [
                    "//button[contains(text(), 'Candidatura Simplificada')]",
                    "//button[contains(text(), 'Candidatar-se')]",
                    "//button[contains(text(), 'Aplicar')]",
                    "//a[contains(text(), 'Candidatura Simplificada')]",
                    "//span[contains(text(), 'Candidatura Simplificada')]/parent::button",
                ]

                botao_encontrado = False
                for xpath in botoes_candidatura:
                    try:
                        botao = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
                        botao.click()
                        print("✅ Botão encontrado e clicado!")
                        botao_encontrado = True
                        time.sleep(2)
                        break
                    except Exception:
                        continue

                if not botao_encontrado:
                    print("⚠️ Botão de candidatura não encontrado automaticamente")
                    print(f"   Por favor, candidate-se manualmente em: {url_vaga}")
                    return False

                # Verificar se abriu um modal ou formulário
                time.sleep(2)

                # Procurar por botão de submit/finalizar
                try:
                    submit_buttons = [
                        "//button[contains(text(), 'Enviar')]",
                        "//button[contains(text(), 'Submeter')]",
                        "//button[contains(text(), 'Finalizar')]",
                        "//button[@type='submit']",
                    ]

                    for xpath in submit_buttons:
                        try:
                            submit = self.driver.find_element(By.XPATH, xpath)
                            if submit.is_displayed():
                                submit.click()
                                print("✅ Candidatura submetida!")
                                time.sleep(2)
                                break
                        except Exception:
                            continue
                except Exception:
                    # Se não encontrar botão de submit, pode ser candidatura de 1 clique
                    print("✅ Candidatura pode ter sido submetida automaticamente")

                self.vagas_candidatadas.append(
                    {
                        "vaga": nome_vaga,
                        "empresa": empresa,
                        "url": url_vaga,
                        "status": "Candidatado",
                        "data": time.strftime("%Y-%m-%d %H:%M:%S"),
                    }
                )

                return True

            except Exception as e:
                print(f"❌ Erro ao candidatar: {str(e)}")
                return False

        except Exception as e:
            print(f"❌ Erro ao acessar vaga: {str(e)}")
            return False

    def executar_candidaturas(self):
        """Executa candidaturas para todas as vagas prioritárias"""

        # URLs das vagas (você precisa copiar as URLs reais do LinkedIn)
        vagas = [
            {
                "nome": "Banco de Talentos - Pessoa Desenvolvedora Full Stack",
                "empresa": "Zallpy Digital",
                "url": "https://www.linkedin.com/jobs/view/4274373847",  # ATUALIZAR COM URL REAL
            },
            {"nome": "Developer Pleno FullStack", "empresa": "CI&T", "url": ""},  # ADICIONAR URL
            {"nome": "Desenvolvedor full stack", "empresa": "TCS", "url": ""},  # ADICIONAR URL
            {"nome": "Frontend Developer", "empresa": "Ascendion", "url": ""},  # ADICIONAR URL
        ]

        print("🚀 Iniciando automação de candidaturas...")
        print("=" * 60)

        for vaga in vagas:
            if vaga["url"]:
                self.candidatar_vaga(vaga["url"], vaga["nome"], vaga["empresa"])
                time.sleep(3)  # Pausa entre candidaturas
            else:
                print(f"⚠️ URL não configurada para: {vaga['nome']} - {vaga['empresa']}")

        # Salvar log
        with open("data/candidaturas_realizadas.json", "w", encoding="utf-8") as f:
            json.dump(self.vagas_candidatadas, f, ensure_ascii=False, indent=2)

        print("\n" + "=" * 60)
        print("✅ Processo concluído!")
        print(f"📊 Total de candidaturas: {len(self.vagas_candidatadas)}")
        print("📝 Log salvo em: candidaturas_realizadas.json")

    def fechar(self):
        """Fecha o navegador"""
        input("\nPressione Enter para fechar o navegador...")
        self.driver.quit()


if __name__ == "__main__":
    print(
        """
    ⚠️  IMPORTANTE:
    1. Você precisa estar LOGADO no LinkedIn
    2. Atualize as URLs das vagas no código
    3. O navegador ficará aberto para você ver o processo
    4. Algumas candidaturas podem precisar de confirmação manual

    Pressione Enter para continuar...
    """
    )
    input()

    automacao = AutomacaoLinkedIn()

    try:
        automacao.executar_candidaturas()
    except KeyboardInterrupt:
        print("\n⚠️ Processo interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro: {str(e)}")
    finally:
        automacao.fechar()
