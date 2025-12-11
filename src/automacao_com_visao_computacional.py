"""
🤖 AUTOMAÇÃO COMPLETA COM VISÃO COMPUTACIONAL
Sistema integrado que usa Selenium + Visão Computacional como fallback
Quando o Selenium falha, a IA assume o controle usando browser tools

REQUISITOS:
pip install selenium webdriver-manager PyPDF2 pdfplumber

USO:
python automacao_com_visao_computacional.py
"""

import json
import os
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

# Tentar importar bibliotecas de PDF (opcional)
try:
    import PyPDF2

    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("⚠️ PyPDF2 não instalado. Instale com: pip install PyPDF2")


class ProcessadorCurriculo:
    """Extrai informações do currículo PDF"""

    def __init__(self, caminho_pdf: str):
        self.caminho_pdf = caminho_pdf
        self.dados = {}

    def extrair_dados(self) -> dict:
        """Extrai dados do currículo"""
        if not PDF_AVAILABLE or not os.path.exists(self.caminho_pdf):
            # Retornar dados padrão baseados no perfil conhecido
            return self._dados_padrao()

        try:
            with open(self.caminho_pdf, "rb") as file:
                pdf_reader = PyPDF2.PdfReader(file)
                texto_completo = ""
                for page in pdf_reader.pages:
                    texto_completo += page.extract_text()

            # Extrair informações básicas
            dados = self._dados_padrao()

            # Tentar extrair email
            import re

            emails = re.findall(
                r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", texto_completo
            )
            if emails:
                dados["email"] = emails[0]

            # Tentar extrair telefone
            telefones = re.findall(r"\(?\d{2}\)?\s?\d{4,5}-?\d{4}", texto_completo)
            if telefones:
                dados["telefone"] = telefones[0]

            return dados

        except Exception as e:
            print(f"⚠️ Erro ao processar PDF: {e}")
            return self._dados_padrao()

    def _dados_padrao(self) -> dict:
        """Retorna dados padrão baseados no perfil conhecido"""
        return {
            "nome": "Harry Schlorke",
            "email": "ti@harryschlorke.com",
            "telefone": "",  # Preencher se disponível
            "localizacao": "Porto Alegre, RS",
            "experiencia": [
                {
                    "empresa": "Edenred Brasil",
                    "cargo": "Analista de Processos e Dados",
                    "periodo": "2023-2024",
                    "descricao": "Automação de processos operacionais, análise de dados e criação de relatórios estratégicos com Power BI",
                }
            ],
            "tecnologias": [
                "React",
                "Next.js",
                "TypeScript",
                "Node.js",
                "PostgreSQL",
                "Prisma",
                "Python",
                "JavaScript",
            ],
            "certificacoes": [
                "Meta Full Stack Developer (Coursera)",
                "Meta Front-End Developer (Coursera)",
                "Advanced React (Coursera)",
            ],
            "portfolio": "harryschlorke.com",
            "github": "github.com/Schlorke",
        }


class AutomacaoComVisaoComputacional:
    """Automação com fallback de visão computacional"""

    def __init__(self, caminho_curriculo: str = None):
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        chrome_options.add_argument("--start-maximized")
        # Permitir automação
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("useAutomationExtension", False)

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), options=chrome_options
        )
        self.wait = WebDriverWait(self.driver, 15)
        self.vagas_candidatadas = []
        self.vagas_analisadas = []

        # Processar currículo
        if caminho_curriculo:
            processador = ProcessadorCurriculo(caminho_curriculo)
            self.dados_curriculo = processador.extrair_dados()
        else:
            processador = ProcessadorCurriculo("harry-schlorke-curriculo.pdf")
            self.dados_curriculo = processador.extrair_dados()

        # Critérios de match
        self.tech_match = {
            "react": 25,
            "next.js": 25,
            "nextjs": 25,
            "typescript": 20,
            "node.js": 20,
            "nodejs": 20,
            "postgresql": 15,
            "prisma": 15,
            "full stack": 20,
            "fullstack": 20,
        }

        self.tech_penalidades = {
            "senior": -25,
            "sênior": -25,
            ".net": -20,
            "java": -15,
            "ruby": -20,
            "rails": -20,
        }

        # Flag para indicar quando precisa de ajuda visual
        self.precisa_ajuda_visual = False
        self.url_atual = None
        self.contexto_ajuda = None

    def calcular_match(self, titulo, descricao=""):
        """Calcula match score da vaga"""
        score = 50
        texto = f"{titulo} {descricao}".lower()

        for tech, pontos in self.tech_match.items():
            if tech in texto:
                score += pontos

        for penal, pontos in self.tech_penalidades.items():
            if penal in texto:
                if penal == ".net" and "react" not in texto:
                    score += pontos
                elif penal == "java" and "javascript" not in texto:
                    score += pontos
                else:
                    score += pontos

        return min(100, max(0, score))

    def buscar_vagas_remotas(self):
        """Busca vagas remotas recentes no LinkedIn"""
        print("🔍 Buscando vagas remotas recentes...")

        url = "https://www.linkedin.com/jobs/search/?keywords=Full%20Stack%20Developer&location=Brasil&f_WT=2&f_TPR=r86400&sortBy=DD"

        self.driver.get(url)
        time.sleep(5)

        print("✅ Página carregada")
        return self.driver.current_url

    def verificar_numero_candidatos(self, url_vaga):
        """Acessa a vaga e verifica número de candidatos"""
        try:
            self.driver.get(url_vaga)
            time.sleep(3)

            num_candidatos = None
            try:
                seletores = [
                    "//span[contains(text(), 'candidatura')]",
                    "//span[contains(text(), 'aplicante')]",
                    "//span[contains(text(), 'menos de')]",
                    "//span[contains(text(), 'até')]",
                ]

                for seletor in seletores:
                    try:
                        elem = self.driver.find_element(By.XPATH, seletor)
                        texto = elem.text.lower()
                        if "menos de" in texto or "até" in texto:
                            import re

                            numeros = re.findall(r"\d+", texto)
                            if numeros:
                                num_candidatos = int(numeros[0])
                                break
                    except Exception:
                        continue
            except Exception:
                pass

            # Obter descrição
            try:
                descricao_elem = self.driver.find_element(
                    By.CSS_SELECTOR, "div.show-more-less-html__markup"
                )
                descricao = descricao_elem.text
            except Exception:
                descricao = ""

            return num_candidatos, descricao

        except Exception as e:
            print(f"⚠️ Erro ao verificar vaga: {str(e)}")
            return None, ""

    def tentar_candidatura_selenium(self, info_vaga):
        """Tenta candidatar usando Selenium"""
        try:
            self.driver.get(info_vaga["link"])
            time.sleep(3)

            # Verificar número de candidatos e calcular match
            num_candidatos, descricao = self.verificar_numero_candidatos(info_vaga["link"])
            match = self.calcular_match(info_vaga["titulo"], descricao)

            print(f"   Match: {match}%")
            if num_candidatos:
                print(f"   Candidatos: {num_candidatos}")

            if match < 70:
                print(f"   ❌ Match baixo ({match}%), ignorando...")
                return False, None

            # Tentar encontrar botão de candidatura
            botoes_candidatura = [
                "//button[contains(., 'Candidatura Simplificada')]",
                "//button[contains(., 'Candidatar-se')]",
                "//button[contains(., 'Aplicar')]",
                "//a[contains(., 'Candidatura Simplificada')]",
                "//span[contains(., 'Candidatura Simplificada')]/ancestor::button",
            ]

            for xpath in botoes_candidatura:
                try:
                    botao = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
                    botao.click()
                    print("   ✅ Botão clicado via Selenium!")
                    time.sleep(2)
                    return True, match
                except Exception:
                    continue

            # Se não encontrou, precisa de ajuda visual
            print("   ⚠️ Botão não encontrado via Selenium")
            print("   🔍 Solicitando ajuda de visão computacional...")

            self.precisa_ajuda_visual = True
            self.url_atual = info_vaga["link"]
            self.contexto_ajuda = {
                "acao": "encontrar_botao_candidatura",
                "vaga": info_vaga,
                "match": match,
                "candidatos": num_candidatos,
            }

            return False, match

        except Exception as e:
            print(f"   ❌ Erro no Selenium: {str(e)}")
            self.precisa_ajuda_visual = True
            self.url_atual = info_vaga["link"]
            self.contexto_ajuda = {"acao": "erro_selenium", "vaga": info_vaga, "erro": str(e)}
            return False, None

    def preencher_formulario_selenium(self):
        """Tenta preencher formulário usando Selenium"""
        try:
            time.sleep(2)

            # Procurar campos comuns
            campos = [
                ("email", ["input[type='email']", "input[name*='email']", "input[id*='email']"]),
                ("telefone", ["input[type='tel']", "input[name*='phone']", "input[id*='phone']"]),
                (
                    "nome",
                    ["input[name*='name']", "input[id*='name']", "input[placeholder*='nome']"],
                ),
            ]

            for campo_tipo, seletores in campos:
                valor = None
                if campo_tipo == "email":
                    valor = self.dados_curriculo.get("email", "")
                elif campo_tipo == "telefone":
                    valor = self.dados_curriculo.get("telefone", "")
                elif campo_tipo == "nome":
                    valor = self.dados_curriculo.get("nome", "")

                if not valor:
                    continue

                for seletor in seletores:
                    try:
                        campo = self.driver.find_element(By.CSS_SELECTOR, seletor)
                        if campo.is_displayed() and not campo.get_attribute("value"):
                            campo.clear()
                            campo.send_keys(valor)
                            print(f"   ✅ Campo {campo_tipo} preenchido")
                            time.sleep(0.5)
                            break
                    except Exception:
                        continue

            # Tentar encontrar botão de submit
            submit_buttons = [
                "//button[contains(., 'Enviar')]",
                "//button[contains(., 'Submeter')]",
                "//button[contains(., 'Finalizar')]",
                "//button[contains(., 'Próximo')]",
                "//button[@type='submit']",
            ]

            for xpath in submit_buttons:
                try:
                    submit = self.driver.find_element(By.XPATH, xpath)
                    if submit.is_displayed():
                        submit.click()
                        print("   ✅ Formulário submetido via Selenium!")
                        time.sleep(2)
                        return True
                except Exception:
                    continue

            # Se não encontrou botão de submit, precisa de ajuda visual
            self.precisa_ajuda_visual = True
            self.contexto_ajuda = {"acao": "encontrar_botao_submit", "formulario_preenchido": True}
            return False

        except Exception as e:
            print(f"   ⚠️ Erro ao preencher formulário: {str(e)}")
            self.precisa_ajuda_visual = True
            self.contexto_ajuda = {"acao": "preencher_formulario", "erro": str(e)}
            return False

    def solicitar_ajuda_visual(self):
        """Solicita ajuda de visão computacional"""
        if not self.precisa_ajuda_visual:
            return True

        print("\n" + "=" * 80)
        print("🔍 SOLICITANDO AJUDA DE VISÃO COMPUTACIONAL")
        print("=" * 80)
        print(f"URL atual: {self.url_atual or self.driver.current_url}")
        print(f"Contexto: {json.dumps(self.contexto_ajuda, indent=2, ensure_ascii=False)}")
        print("\n⚠️ O sistema Python pausou e precisa de ajuda visual.")
        print("📋 Instruções para a IA:")
        print("   1. Navegue para a URL acima no browser")
        print("   2. Use visão computacional (snapshot) para identificar elementos")
        print("   3. Clique nos botões necessários (Candidatura Simplificada, Enviar, etc.)")
        print("   4. Preencha formulários usando dados do currículo")
        print("   5. Após concluir, pressione Enter para continuar")
        print("=" * 80)

        # Salvar contexto em arquivo para a IA ler
        contexto_file = "data/contexto_ajuda_visual.json"
        with open(contexto_file, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "url": self.url_atual or self.driver.current_url,
                    "contexto": self.contexto_ajuda,
                    "dados_curriculo": self.dados_curriculo,
                    "timestamp": datetime.now().isoformat(),
                },
                f,
                ensure_ascii=False,
                indent=2,
            )

        print(f"\n💾 Contexto salvo em: {contexto_file}")
        print("⏳ Aguardando intervenção visual...")

        input("\n✅ Pressione Enter após a IA concluir a intervenção visual...")

        # Resetar flag
        self.precisa_ajuda_visual = False
        return True

    def candidatar_vaga(self, info_vaga):
        """Candidata-se a uma vaga com fallback visual"""
        try:
            print(f"\n🎯 Processando: {info_vaga['titulo']} - {info_vaga['empresa']}")
            print(f"   Link: {info_vaga['link']}")

            # Tentar candidatura via Selenium
            sucesso_selenium, match = self.tentar_candidatura_selenium(info_vaga)

            if not sucesso_selenium and match is None:
                print("   ❌ Erro ao processar vaga")
                return False

            if match and match < 70:
                print(f"   ❌ Match baixo ({match}%), ignorando...")
                return False

            # Se Selenium falhou, solicitar ajuda visual
            if not sucesso_selenium:
                self.solicitar_ajuda_visual()

            # Tentar preencher formulário (se apareceu)
            time.sleep(2)
            self.preencher_formulario_selenium()

            # Se ainda precisa de ajuda, solicitar novamente
            if self.precisa_ajuda_visual:
                self.solicitar_ajuda_visual()

            # Registrar candidatura
            self.vagas_candidatadas.append(
                {
                    "titulo": info_vaga["titulo"],
                    "empresa": info_vaga["empresa"],
                    "localizacao": info_vaga.get("localizacao", ""),
                    "link": info_vaga["link"],
                    "match": match,
                    "status": "Candidatado",
                    "data_candidatura": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "metodo": "Selenium" if sucesso_selenium else "Visão Computacional",
                }
            )

            print("   ✅ Candidatura registrada!")
            return True

        except Exception as e:
            print(f"   ❌ Erro: {str(e)}")
            return False

    def executar(self):
        """Executa o processo completo"""
        print("=" * 80)
        print("🤖 AUTOMAÇÃO COM VISÃO COMPUTACIONAL - VAGAS REMOTAS")
        print("=" * 80)
        print("\n⚠️  IMPORTANTE:")
        print("1. Você precisa estar LOGADO no LinkedIn")
        print("2. O navegador ficará aberto para você ver o processo")
        print("3. Quando o Selenium falhar, a IA assumirá o controle visualmente")
        print("4. Dados do currículo serão usados para preencher formulários")
        print("\nPressione Enter para continuar...")
        input()

        try:
            # Buscar vagas
            self.buscar_vagas_remotas()

            # Lista de vagas prioritárias
            vagas_prioritarias = [
                {
                    "titulo": "Banco de Talentos - Pessoa Desenvolvedora Full Stack",
                    "empresa": "Zallpy Digital",
                    "localizacao": "Brasil (Remoto)",
                    "link": "https://www.linkedin.com/jobs/view/4274373847",
                    "data_publicacao": "Recente",
                    "candidatura_simplificada": True,
                    "match_estimado": 90,
                },
                {
                    "titulo": "Senior Full Stack Engineer (React + Node)",
                    "empresa": "Qubika América Latina",
                    "localizacao": "Brasil (Remoto)",
                    "link": "https://www.linkedin.com/jobs/view/4343054221",
                    "data_publicacao": "Há 20 minutos",
                    "candidatura_simplificada": True,
                    "match_estimado": 85,
                },
                {
                    "titulo": "Developer Pleno FullStack",
                    "empresa": "CI&T",
                    "localizacao": "Brasil (Remoto)",
                    "link": "https://www.linkedin.com/jobs/collections/remote-jobs/?currentJobId=4342130509",
                    "data_publicacao": "Recente",
                    "candidatura_simplificada": True,
                    "match_estimado": 80,
                },
            ]

            print("\n" + "=" * 80)
            print("📋 VAGAS PRIORITÁRIAS IDENTIFICADAS:")
            print("=" * 80)

            for i, vaga in enumerate(vagas_prioritarias, 1):
                print(f"\n{i}. {vaga['titulo']} - {vaga['empresa']}")
                print(f"   Match estimado: {vaga['match_estimado']}%")

            print("\n" + "=" * 80)
            print("🚀 INICIANDO CANDIDATURAS...")
            print("=" * 80)

            # Candidatar para vagas
            for vaga in vagas_prioritarias:
                if vaga["link"]:
                    self.candidatar_vaga(vaga)
                    time.sleep(3)

            # Salvar log
            with open("data/candidaturas_otimizadas.json", "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "data": datetime.now().isoformat(),
                        "total_candidatadas": len(self.vagas_candidatadas),
                        "vagas": self.vagas_candidatadas,
                    },
                    f,
                    ensure_ascii=False,
                    indent=2,
                )

            print("\n" + "=" * 80)
            print("✅ PROCESSO CONCLUÍDO!")
            print("=" * 80)
            print(f"📊 Total de candidaturas: {len(self.vagas_candidatadas)}")
            print("📝 Log salvo em: candidaturas_otimizadas.json")

            if self.vagas_candidatadas:
                print("\n📋 VAGAS CANDIDATADAS:")
                for vaga in self.vagas_candidatadas:
                    print(f"   ✅ {vaga['titulo']} - {vaga['empresa']} (Match: {vaga['match']}%)")

        except KeyboardInterrupt:
            print("\n⚠️ Processo interrompido pelo usuário")
        except Exception as e:
            print(f"\n❌ Erro: {str(e)}")
        finally:
            input("\nPressione Enter para fechar o navegador...")
            self.driver.quit()


if __name__ == "__main__":
    # Tentar encontrar currículo
    caminhos_curriculo = [
        "assets/harry-schlorke-curriculo.pdf",
        "harry-schlorke-curriculo.pdf",  # Fallback para compatibilidade
        os.path.join(
            os.path.expanduser("~"), "upload", "pasted_file_305v3F_harry-schlorke-curriculo.pdf"
        ),
    ]

    curriculo_encontrado = None
    for caminho in caminhos_curriculo:
        if os.path.exists(caminho):
            curriculo_encontrado = caminho
            break

    automacao = AutomacaoComVisaoComputacional(curriculo_encontrado)
    automacao.executar()
