"""
Automação de Candidaturas LinkedIn
Sistema para analisar e candidatar-se automaticamente às melhores vagas
"""

from dataclasses import dataclass


@dataclass
class Vaga:
    titulo: str
    empresa: str
    localizacao: str
    match_score: int
    status: str
    link: str
    prioridade: str = "MÉDIA"

    def __str__(self):
        return f"{self.titulo} - {self.empresa} ({self.localizacao}) - Match: {self.match_score}%"


class AutomacaoCandidaturas:
    def __init__(self):
        self.vagas_analisadas = []
        self.vagas_priorizadas = []
        self.criterios_match = {
            "Full Stack": 90,
            "React": 95,
            "Next.js": 95,
            "TypeScript": 95,
            "Node.js": 90,
            "PostgreSQL": 85,
            "Backend": 85,
            "Frontend": 80,
            "JavaScript": 85,
            "Remoto": 10,  # Bônus
            "Porto Alegre": 15,  # Bônus localização
            "São Leopoldo": 10,  # Bônus localização próxima
        }

    def calcular_match(self, titulo: str, descricao: str, localizacao: str) -> int:
        """Calcula o match score baseado nas tecnologias e localização"""
        score = 50  # Base

        texto_completo = f"{titulo} {descricao}".lower()
        localizacao_lower = localizacao.lower()

        # Verificar tecnologias
        for tecnologia, pontos in self.criterios_match.items():
            if tecnologia.lower() in texto_completo:
                score += pontos

        # Bônus de localização
        if "porto alegre" in localizacao_lower or "poa" in localizacao_lower:
            score += 15
        elif "são leopoldo" in localizacao_lower:
            score += 10
        elif "remoto" in localizacao_lower:
            score += 10

        # Penalidades
        if "senior" in texto_completo and "pleno" not in texto_completo:
            score -= 20  # Você é Júnior/Pleno
        if ".net" in texto_completo and "react" not in texto_completo:
            score -= 15  # .NET não é seu forte
        if "java" in texto_completo and "javascript" not in texto_completo:
            score -= 10  # Java não é seu forte

        return min(100, max(0, score))

    def priorizar_vagas(self, vagas: list[Vaga]) -> list[Vaga]:
        """Prioriza vagas baseado no match score"""
        return sorted(vagas, key=lambda x: x.match_score, reverse=True)

    def filtrar_vagas_ideais(self, vagas: list[Vaga], min_match: int = 80) -> list[Vaga]:
        """Filtra apenas vagas com match alto"""
        return [v for v in vagas if v.match_score >= min_match]

    def gerar_relatorio(self, vagas: list[Vaga]) -> str:
        """Gera relatório das vagas analisadas"""
        relatorio = "=" * 80 + "\n"
        relatorio += "RELATÓRIO DE ANÁLISE DE VAGAS - LINKEDIN\n"
        relatorio += "=" * 80 + "\n\n"

        # Vagas prioritárias
        prioritarias = [v for v in vagas if v.match_score >= 85]
        if prioritarias:
            relatorio += "🔥 VAGAS PRIORITÁRIAS (Match ≥ 85%):\n"
            relatorio += "-" * 80 + "\n"
            for i, vaga in enumerate(prioritarias, 1):
                relatorio += f"{i}. {vaga.titulo}\n"
                relatorio += f"   Empresa: {vaga.empresa}\n"
                relatorio += f"   Localização: {vaga.localizacao}\n"
                relatorio += f"   Match: {vaga.match_score}%\n"
                relatorio += f"   Status: {vaga.status}\n"
                relatorio += f"   Prioridade: {vaga.prioridade}\n\n"

        # Vagas médias
        medias = [v for v in vagas if 70 <= v.match_score < 85]
        if medias:
            relatorio += "📋 VAGAS COM MATCH MÉDIO (70-84%):\n"
            relatorio += "-" * 80 + "\n"
            for i, vaga in enumerate(medias, 1):
                relatorio += f"{i}. {vaga.titulo} - {vaga.empresa} ({vaga.match_score}%)\n"
            relatorio += "\n"

        # Estatísticas
        relatorio += "📊 ESTATÍSTICAS:\n"
        relatorio += "-" * 80 + "\n"
        relatorio += f"Total de vagas analisadas: {len(vagas)}\n"
        relatorio += f"Vagas prioritárias (≥85%): {len(prioritarias)}\n"
        relatorio += f"Vagas com match médio (70-84%): {len(medias)}\n"
        relatorio += f"Match médio geral: {sum(v.match_score for v in vagas) / len(vagas):.1f}%\n"

        return relatorio


# Exemplo de uso
if __name__ == "__main__":
    automacao = AutomacaoCandidaturas()

    # Vagas identificadas (exemplo)
    vagas_exemplo = [
        Vaga(
            titulo="Full Stack Engineer",
            empresa="HCLTech",
            localizacao="São Leopoldo, RS (Híbrido)",
            match_score=95,
            status="Você seria um dos melhores candidatos",
            link="",
            prioridade="MÁXIMA",
        ),
        Vaga(
            titulo="Back End Developer",
            empresa="Getnet",
            localizacao="Porto Alegre, RS (Híbrido)",
            match_score=90,
            status="3 ex-funcionários da Edenred trabalham aqui",
            link="",
            prioridade="MÁXIMA",
        ),
        Vaga(
            titulo="Desenvolvedor Full Stack",
            empresa="TCS",
            localizacao="São Paulo, SP (Remoto)",
            match_score=75,
            status="Avaliando candidatura",
            link="",
            prioridade="MÉDIA",
        ),
    ]

    print(automacao.gerar_relatorio(vagas_exemplo))
