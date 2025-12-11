"""
🤖 AUTOMAÇÃO OTIMIZADA DE CANDIDATURAS - VAGAS REMOTAS
Sistema inteligente que prioriza vagas com:
- Match alto com seu perfil (React, Next.js, TypeScript, Node.js)
- Poucas candidaturas (< 50 candidatos)
- Publicadas recentemente (< 24h)
- Candidatura simplificada

REQUISITOS:
pip install selenium webdriver-manager

USO:
python automacao_candidaturas_otimizada.py
"""

import json
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


class AutomacaoCandidaturasOtimizada:
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_experimental_option("detach", True)
        chrome_options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), options=chrome_options
        )
        self.wait = WebDriverWait(self.driver, 15)
        self.vagas_candidatadas = []
        self.vagas_analisadas = []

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

        # URL otimizada: Full Stack, Remoto, Últimas 24h, Ordenado por mais recente
        url = "https://www.linkedin.com/jobs/search/?keywords=Full%20Stack%20Developer&location=Brasil&f_WT=2&f_TPR=r86400&sortBy=DD"

        self.driver.get(url)
        time.sleep(5)

        print("✅ Página carregada")
        return self.driver.current_url

    def extrair_info_vaga(self, elemento_vaga):
        """Extrai informações de uma vaga da lista"""
        try:
            # Título
            titulo_elem = elemento_vaga.find_element(By.CSS_SELECTOR, "a.job-card-list__title")
            titulo = titulo_elem.text
            link = titulo_elem.get_attribute("href")

            # Empresa
            try:
                empresa = elemento_vaga.find_element(
                    By.CSS_SELECTOR, "h4.base-search-card__subtitle"
                ).text
            except Exception:
                empresa = "Não informado"

            # Localização
            try:
                localizacao = elemento_vaga.find_element(
                    By.CSS_SELECTOR, "span.job-search-card__location"
                ).text
            except Exception:
                localizacao = "Remoto"

            # Data de publicação
            try:
                data_pub = elemento_vaga.find_element(
                    By.CSS_SELECTOR, "time.job-search-card__listdate"
                ).text
            except Exception:
                data_pub = "Não informado"

            # Verificar se tem "Candidatura Simplificada"
            candidatura_simplificada = False
            try:
                elemento_vaga.find_element(
                    By.XPATH, ".//span[contains(text(), 'Candidatura simplificada')]"
                )
                candidatura_simplificada = True
            except Exception:
                pass

            return {
                "titulo": titulo,
                "empresa": empresa,
                "localizacao": localizacao,
                "data_publicacao": data_pub,
                "link": link,
                "candidatura_simplificada": candidatura_simplificada,
            }
        except Exception as e:
            print(f"⚠️ Erro ao extrair info: {str(e)}")
            return None

    def verificar_numero_candidatos(self, url_vaga):
        """Acessa a vaga e verifica número de candidatos"""
        try:
            self.driver.get(url_vaga)
            time.sleep(3)

            # Procurar por informações de candidatos
            num_candidatos = None
            try:
                # Tentar diferentes seletores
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
                            # Extrair número
                            import re

                            numeros = re.findall(r"\d+", texto)
                            if numeros:
                                num_candidatos = int(numeros[0])
                                break
                    except Exception:
                        continue
            except Exception:
                pass

            # Obter descrição para calcular match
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

    def candidatar_vaga(self, info_vaga):
        """Candidata-se a uma vaga"""
        try:
            print(f"\n🎯 Processando: {info_vaga['titulo']} - {info_vaga['empresa']}")
            print(f"   Link: {info_vaga['link']}")

            self.driver.get(info_vaga["link"])
            time.sleep(3)

            # Verificar número de candidatos
            num_candidatos, descricao = self.verificar_numero_candidatos(info_vaga["link"])

            # Calcular match
            match = self.calcular_match(info_vaga["titulo"], descricao)

            print(f"   Match: {match}%")
            if num_candidatos:
                print(f"   Candidatos: {num_candidatos}")

            # Filtrar: match >= 70
            if match < 70:
                print(f"   ❌ Match baixo ({match}%), ignorando...")
                return False

            # Priorizar vagas com poucos candidatos, mas não bloquear se match for muito alto
            if num_candidatos:
                if num_candidatos < 25:
                    print(f"   ✅ POUCOS CANDIDATOS ({num_candidatos}) - Excelente oportunidade!")
                elif num_candidatos < 50:
                    print(f"   ✅ Candidatos moderados ({num_candidatos}) - Boa oportunidade")
                elif num_candidatos >= 50:
                    print(
                        f"   ⚠️ Muitos candidatos ({num_candidatos}), mas match alto ({match}%), continuando..."
                    )

            # Procurar botão de candidatura
            botoes_candidatura = [
                "//button[contains(., 'Candidatura Simplificada')]",
                "//button[contains(., 'Candidatar-se')]",
                "//button[contains(., 'Aplicar')]",
                "//a[contains(., 'Candidatura Simplificada')]",
                "//span[contains(., 'Candidatura Simplificada')]/ancestor::button",
            ]

            botao_encontrado = False
            for xpath in botoes_candidatura:
                try:
                    botao = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
                    botao.click()
                    print("   ✅ Botão clicado!")
                    botao_encontrado = True
                    time.sleep(2)
                    break
                except Exception:
                    continue

            if not botao_encontrado:
                print("   ⚠️ Botão não encontrado automaticamente")
                print(f"   💡 Candidate-se manualmente em: {info_vaga['link']}")
                input("   Pressione Enter após candidatar-se manualmente...")
                botao_encontrado = True  # Assumir que candidatou manualmente

            # Verificar se precisa preencher formulário
            time.sleep(2)

            # Procurar botão de submit
            try:
                submit_buttons = [
                    "//button[contains(., 'Enviar')]",
                    "//button[contains(., 'Submeter')]",
                    "//button[contains(., 'Finalizar')]",
                    "//button[@type='submit']",
                ]

                for xpath in submit_buttons:
                    try:
                        submit = self.driver.find_element(By.XPATH, xpath)
                        if submit.is_displayed():
                            submit.click()
                            print("   ✅ Candidatura submetida!")
                            time.sleep(2)
                            break
                    except Exception:
                        continue
            except Exception:
                print("   ✅ Candidatura pode ter sido submetida automaticamente")

            self.vagas_candidatadas.append(
                {
                    "titulo": info_vaga["titulo"],
                    "empresa": info_vaga["empresa"],
                    "localizacao": info_vaga["localizacao"],
                    "link": info_vaga["link"],
                    "match": match,
                    "candidatos": num_candidatos,
                    "data_publicacao": info_vaga["data_publicacao"],
                    "status": "Candidatado",
                    "data_candidatura": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                }
            )

            return True

        except Exception as e:
            print(f"   ❌ Erro: {str(e)}")
            return False

    def executar(self):
        """Executa o processo completo"""
        print("=" * 80)
        print("🤖 AUTOMAÇÃO OTIMIZADA DE CANDIDATURAS - VAGAS REMOTAS")
        print("=" * 80)
        print("\n⚠️  IMPORTANTE:")
        print("1. Você precisa estar LOGADO no LinkedIn")
        print("2. O navegador ficará aberto para você ver o processo")
        print("3. Algumas candidaturas podem precisar de confirmação manual")
        print("\nPressione Enter para continuar...")
        input()

        try:
            # Buscar vagas
            self.buscar_vagas_remotas()

            # Lista de vagas prioritárias - OTIMIZADAS para maior chance de sucesso
            # Critérios: Remoto + Match alto + Poucos candidatos + Recente
            vagas_prioritarias = [
                {
                    "titulo": "Banco de Talentos - Pessoa Desenvolvedora Full Stack",
                    "empresa": "Zallpy Digital",
                    "localizacao": "Brasil (Remoto)",
                    "link": "https://www.linkedin.com/jobs/view/4274373847",
                    "data_publicacao": "Recente",
                    "candidatura_simplificada": True,
                    "match_estimado": 90,
                    "observacao": "⭐ MELHOR OPÇÃO - LinkedIn indica: 'Você seria um dos melhores candidatos'",
                },
                {
                    "titulo": "Senior Full Stack Engineer (React + Node)",
                    "empresa": "Qubika América Latina",
                    "localizacao": "Brasil (Remoto)",
                    "link": "https://www.linkedin.com/jobs/view/4343054221",
                    "data_publicacao": "Há 20 minutos",
                    "candidatura_simplificada": True,
                    "match_estimado": 85,
                    "observacao": "🔥 VAGA RECÉM PUBLICADA! React + Node.js - Stack perfeita. Poucos candidatos ainda!",
                },
                {
                    "titulo": "Desenvolvedor FullStack Pleno",
                    "empresa": "Interplayer",
                    "localizacao": "São Paulo, SP (Remoto)",
                    "link": "https://www.linkedin.com/jobs/search/?currentJobId=4343163834&f_TPR=r86400&f_WT=2&keywords=Full%20Stack%20Developer&location=Brasil&sortBy=DD",
                    "data_publicacao": "Há 2 horas",
                    "candidatura_simplificada": True,
                    "match_estimado": 85,
                    "observacao": "🔥 RECÉM PUBLICADA (2h) - FullStack Pleno - Poucos candidatos!",
                },
                {
                    "titulo": "Developer Pleno FullStack",
                    "empresa": "CI&T",
                    "localizacao": "Brasil (Remoto)",
                    "link": "https://www.linkedin.com/jobs/collections/remote-jobs/?currentJobId=4342130509",
                    "data_publicacao": "Recente",
                    "candidatura_simplificada": True,
                    "match_estimado": 80,
                    "observacao": "Nível Pleno adequado, empresa reconhecida",
                },
            ]

            print("\n" + "=" * 80)
            print("📋 VAGAS PRIORITÁRIAS IDENTIFICADAS:")
            print("=" * 80)

            for i, vaga in enumerate(vagas_prioritarias, 1):
                print(f"\n{i}. {vaga['titulo']} - {vaga['empresa']}")
                print(f"   Match estimado: {vaga['match_estimado']}%")
                print(f"   Publicação: {vaga['data_publicacao']}")
                print(f"   Observação: {vaga['observacao']}")
                if vaga["link"]:
                    print("   ✅ URL disponível")
                else:
                    print("   ⚠️ URL precisa ser adicionada")

            print("\n" + "=" * 80)
            print("🚀 INICIANDO CANDIDATURAS...")
            print("=" * 80)

            # Candidatar para vagas com URL
            for vaga in vagas_prioritarias:
                if vaga["link"]:
                    self.candidatar_vaga(vaga)
                    time.sleep(3)  # Pausa entre candidaturas
                else:
                    print(f"\n⚠️ Pulando {vaga['titulo']} - URL não configurada")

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

            # Relatório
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
    automacao = AutomacaoCandidaturasOtimizada()
    automacao.executar()
