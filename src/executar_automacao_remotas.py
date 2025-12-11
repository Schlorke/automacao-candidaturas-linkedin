"""
🤖 AUTOMAÇÃO DE CANDIDATURAS - VAGAS REMOTAS LINKEDIN
Sistema automatizado para análise e candidatura em vagas remotas
"""

import json
from dataclasses import dataclass
from datetime import datetime


@dataclass
class VagaRemota:
    titulo: str
    empresa: str
    localizacao: str
    match_score: int
    status: str
    link: str
    candidatura_simplificada: bool = False
    prioridade: str = "MÉDIA"
    observacoes: str = ""

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "empresa": self.empresa,
            "localizacao": self.localizacao,
            "match_score": self.match_score,
            "status": self.status,
            "candidatura_simplificada": self.candidatura_simplificada,
            "prioridade": self.prioridade,
            "observacoes": self.observacoes,
        }


class AutomacaoVagasRemotas:
    def __init__(self):
        self.vagas_analisadas: list[VagaRemota] = []
        self.vagas_para_candidatar: list[VagaRemota] = []
        self.vagas_candidatadas: list[VagaRemota] = []

        # Critérios de match (pontuação)
        self.tech_scores = {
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
            "backend": 15,
            "frontend": 12,
            "javascript": 15,
            "remoto": 10,  # Bônus
        }

        # Penalidades
        self.penalidades = {
            "senior": -25,
            "sênior": -25,
            ".net": -20,  # Se não tiver React
            "java": -15,  # Se não tiver JavaScript
            "ruby": -20,
            "rails": -20,
            "jde": -30,  # Sistema específico
        }

    def calcular_match(self, titulo: str, descricao: str = "", localizacao: str = "") -> int:
        """Calcula o match score baseado nas tecnologias"""
        score = 50  # Base

        texto_completo = f"{titulo} {descricao}".lower()

        # Verificar tecnologias positivas
        tech_encontradas = []
        for tech, pontos in self.tech_scores.items():
            if tech in texto_completo:
                score += pontos
                tech_encontradas.append(tech)

        # Aplicar penalidades
        for penalidade, pontos in self.penalidades.items():
            if penalidade in texto_completo:
                # Verificar se há tecnologia compensatória
                if penalidade == ".net" and "react" not in texto_completo:
                    score += pontos
                elif penalidade == "java" and "javascript" not in texto_completo:
                    score += pontos
                else:
                    score += pontos

        # Bônus para remoto
        if "remoto" in localizacao.lower():
            score += 10

        # Bônus para candidatura simplificada (será verificado depois)

        return min(100, max(0, score))

    def analisar_vagas_identificadas(self):
        """Analisa as vagas remotas identificadas na página do LinkedIn"""

        # Vagas identificadas do snapshot
        vagas_raw = [
            {
                "titulo": "Desenvolvedor full stack",
                "empresa": "Tata Consultancy Service",
                "localizacao": "Brasil (Remoto)",
                "status": "Visualizado, 4 de 9 correspondências",
                "candidatura_simplificada": True,
                "observacoes": "Empresa leva 1 semana para avaliar",
            },
            {
                "titulo": "JDE Developer",
                "empresa": "HCLTech",
                "localizacao": "Brasil (Remoto)",
                "status": "Avaliando candidatura",
                "candidatura_simplificada": True,
                "observacoes": "JDE não é sua stack",
            },
            {
                "titulo": "Ruby on Rails Developer",
                "empresa": "Sky Systems, Inc.",
                "localizacao": "Brasil (Remoto)",
                "status": "Avaliando candidatura",
                "candidatura_simplificada": True,
                "observacoes": "Ruby não é sua stack",
            },
            {
                "titulo": "Developer Pleno FullStack",
                "empresa": "CI&T",
                "localizacao": "Brasil (Remoto)",
                "status": "Avaliando candidatura",
                "candidatura_simplificada": True,
                "observacoes": "Pleno é adequado, FullStack é ideal",
            },
            {
                "titulo": "Banco de Talentos - Pessoa Desenvolvedora Full Stack",
                "empresa": "Zallpy Digital",
                "localizacao": "Brasil (Remoto)",
                "status": "Você seria um dos melhores candidatos",
                "candidatura_simplificada": True,
                "observacoes": "MELHOR OPÇÃO - Match alto indicado pelo LinkedIn",
            },
            {
                "titulo": "Frontend Developer",
                "empresa": "Ascendion",
                "localizacao": "Brasil (Remoto)",
                "status": "Disponível",
                "candidatura_simplificada": True,
                "observacoes": "Frontend pode ser interessante",
            },
            {
                "titulo": "Desenvolvedor FullStack",
                "empresa": "Grupo Mooven",
                "localizacao": "São Paulo e Região (Remoto)",
                "status": "Há 10 meses",
                "candidatura_simplificada": False,
                "observacoes": "Vaga antiga (10 meses)",
            },
        ]

        # Processar vagas
        for vaga_data in vagas_raw:
            match = self.calcular_match(
                vaga_data["titulo"], vaga_data.get("observacoes", ""), vaga_data["localizacao"]
            )

            # Determinar prioridade
            if match >= 85:
                prioridade = "MÁXIMA"
            elif match >= 70:
                prioridade = "ALTA"
            elif match >= 50:
                prioridade = "MÉDIA"
            else:
                prioridade = "BAIXA"

            vaga = VagaRemota(
                titulo=vaga_data["titulo"],
                empresa=vaga_data["empresa"],
                localizacao=vaga_data["localizacao"],
                match_score=match,
                status=vaga_data["status"],
                link="",  # Será preenchido durante automação
                candidatura_simplificada=vaga_data.get("candidatura_simplificada", False),
                prioridade=prioridade,
                observacoes=vaga_data.get("observacoes", ""),
            )

            self.vagas_analisadas.append(vaga)

            # Filtrar vagas para candidatar (match >= 70 e candidatura simplificada)
            if match >= 70 and vaga.candidatura_simplificada:
                # Ignorar vagas muito antigas
                if "10 meses" not in vaga.status.lower() and "10 me" not in vaga.status.lower():
                    self.vagas_para_candidatar.append(vaga)

    def gerar_relatorio(self) -> str:
        """Gera relatório completo das vagas"""
        relatorio = "=" * 90 + "\n"
        relatorio += "RELATORIO DE AUTOMACAO - VAGAS REMOTAS\n"
        relatorio += "=" * 90 + "\n"
        relatorio += f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n"

        # Vagas para candidatar (prioritárias)
        if self.vagas_para_candidatar:
            relatorio += ">>> VAGAS PARA CANDIDATAR (Match >= 70%):\n"
            relatorio += "-" * 90 + "\n"
            for i, vaga in enumerate(
                sorted(self.vagas_para_candidatar, key=lambda x: x.match_score, reverse=True), 1
            ):
                relatorio += f"\n{i}. {vaga.titulo}\n"
                relatorio += f"   Empresa: {vaga.empresa}\n"
                relatorio += f"   Localizacao: {vaga.localizacao}\n"
                relatorio += f"   Match Score: {vaga.match_score}% [PRIORITARIA]\n"
                relatorio += f"   Prioridade: {vaga.prioridade}\n"
                relatorio += f"   Status: {vaga.status}\n"
                relatorio += f"   Candidatura Simplificada: {'[SIM]' if vaga.candidatura_simplificada else '[NAO]'}\n"
                if vaga.observacoes:
                    relatorio += f"   Observacoes: {vaga.observacoes}\n"
            relatorio += "\n"

        # Todas as vagas analisadas
        relatorio += "TODAS AS VAGAS ANALISADAS:\n"
        relatorio += "-" * 90 + "\n"
        for i, vaga in enumerate(
            sorted(self.vagas_analisadas, key=lambda x: x.match_score, reverse=True), 1
        ):
            marcador = (
                "[ALTA]"
                if vaga.match_score >= 85
                else "[MEDIA]" if vaga.match_score >= 70 else "[BAIXA]"
            )
            relatorio += f"{marcador} {i}. {vaga.titulo} - {vaga.empresa} ({vaga.match_score}%)\n"
        relatorio += "\n"

        # Estatísticas
        relatorio += "ESTATISTICAS:\n"
        relatorio += "-" * 90 + "\n"
        relatorio += f"Total de vagas analisadas: {len(self.vagas_analisadas)}\n"
        relatorio += f"Vagas para candidatar (>=70%): {len(self.vagas_para_candidatar)}\n"
        relatorio += f"Vagas com match >=85%: {len([v for v in self.vagas_analisadas if v.match_score >= 85])}\n"
        relatorio += f"Vagas com match 70-84%: {len([v for v in self.vagas_analisadas if 70 <= v.match_score < 85])}\n"
        if self.vagas_analisadas:
            match_medio = sum(v.match_score for v in self.vagas_analisadas) / len(
                self.vagas_analisadas
            )
            relatorio += f"Match medio: {match_medio:.1f}%\n"

        relatorio += "\n" + "=" * 90 + "\n"

        return relatorio

    def salvar_log(self, filename: str = "data/log_candidaturas.json"):
        """Salva log das candidaturas em JSON"""
        log_data = {
            "data": datetime.now().isoformat(),
            "vagas_analisadas": [v.to_dict() for v in self.vagas_analisadas],
            "vagas_para_candidatar": [v.to_dict() for v in self.vagas_para_candidatar],
            "vagas_candidatadas": [v.to_dict() for v in self.vagas_candidatadas],
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(log_data, f, ensure_ascii=False, indent=2)

        print(f"✅ Log salvo em: {filename}")


if __name__ == "__main__":
    import io
    import sys

    # Configurar stdout para UTF-8
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

    print("Iniciando automacao de candidaturas para vagas remotas...\n")

    automacao = AutomacaoVagasRemotas()
    automacao.analisar_vagas_identificadas()

    # Gerar relatório
    relatorio = automacao.gerar_relatorio()
    print(relatorio)

    # Salvar log
    automacao.salvar_log()

    # Salvar relatório em arquivo
    with open("data/relatorio_vagas_remotas.txt", "w", encoding="utf-8") as f:
        f.write(relatorio)

    print("\nAnalise concluida!")
    print(f"{len(automacao.vagas_para_candidatar)} vagas prontas para candidatura automatica")
    print("\nPROXIMOS PASSOS:")
    print("1. Revisar o relatorio: relatorio_vagas_remotas.txt")
    print("2. Executar candidaturas automaticas nas vagas prioritarias")
    print("3. Acompanhar status das candidaturas")
