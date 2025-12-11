#!/usr/bin/env python3
"""
Script de tarefas para o projeto - Alternativa ao Makefile
Funciona em qualquer sistema operacional sem dependências extras
"""
import shutil
import subprocess
import sys


def get_python_cmd():
    """Retorna o comando Python apropriado (py no Windows, python3/python no Linux/Mac)"""
    if sys.platform == "win32":
        # Windows: tenta usar 'py' (launcher), fallback para 'python'
        if shutil.which("py"):
            return "py"
        return "python"
    else:
        # Linux/Mac: tenta python3, fallback para python
        if shutil.which("python3"):
            return "python3"
        return "python"


PYTHON_CMD = get_python_cmd()


def run_command(cmd: list[str], description: str, shell: bool = False) -> bool:
    """Executa um comando e retorna True se sucesso"""
    print(f"[*] {description}...")
    try:
        # No Windows, usar shell=True para comandos como pnpm
        if sys.platform == "win32" and cmd[0] in ["pnpm", "npm"]:
            shell = True
            cmd_str = " ".join(cmd)
        else:
            cmd_str = cmd

        result = subprocess.run(
            cmd_str if shell else cmd,
            check=True,
            capture_output=True,
            shell=shell,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if result.stdout:
            print(result.stdout)
        print(f"[OK] {description} concluido!\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERRO] {e}")
        if e.stdout:
            print(e.stdout)
        if e.stderr:
            print(e.stderr)
        return False
    except FileNotFoundError:
        print(f"[ERRO] Comando nao encontrado: {cmd[0]}")
        return False


def lint():
    """Verifica erros de linting"""
    return run_command([PYTHON_CMD, "-m", "ruff", "check", "."], "Verificando erros de linting")


def lint_fix():
    """Corrige erros de linting automaticamente"""
    return run_command(
        [PYTHON_CMD, "-m", "ruff", "check", "--fix", "."], "Corrigindo erros de linting"
    )


def format_code():
    """Formata código Python"""
    return run_command([PYTHON_CMD, "-m", "black", "."], "Formatando código Python")


def format_check():
    """Verifica formatação sem alterar"""
    return run_command([PYTHON_CMD, "-m", "black", "--check", "."], "Verificando formatação Python")


def format_md():
    """Formata arquivos Markdown"""
    if not shutil.which("pnpm"):
        print("[AVISO] pnpm nao encontrado. Instale com: npm install -g pnpm")
        return False
    return run_command(["pnpm", "format:md"], "Formatando arquivos Markdown")


def format_all():
    """Formata tudo (Python + Markdown)"""
    success = format_code()
    if success:
        format_md()
    return success


def check_all():
    """Verifica tudo (lint + format)"""
    lint_ok = lint()
    format_ok = format_check()

    # Tentar verificar Markdown se pnpm disponível (opcional)
    try:
        subprocess.run(
            ["pnpm", "format:md:check"],
            check=True,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass  # Prettier é opcional

    if lint_ok and format_ok:
        print("[OK] Tudo verificado com sucesso!")
        return True
    else:
        print("[ERRO] Alguns problemas encontrados")
        return False


def install():
    """Instala dependências principais"""
    print("[*] Instalando dependencias principais...")
    return run_command(
        [PYTHON_CMD, "-m", "pip", "install", "-r", "requirements.txt"],
        "Instalando dependencias do projeto",
    )


def install_dev():
    """Instala dependências de desenvolvimento"""
    print("[*] Instalando dependencias de desenvolvimento...")
    py_ok = run_command(
        [PYTHON_CMD, "-m", "pip", "install", "-r", "requirements-dev.txt"],
        "Instalando dependencias de desenvolvimento",
    )

    # Prettier é opcional (apenas para Markdown)
    print("[*] Instalando Prettier (opcional)...")
    if shutil.which("pnpm"):
        node_ok = run_command(["pnpm", "install"], "Instalando Prettier via pnpm")
    else:
        print("[AVISO] pnpm nao encontrado. Prettier e opcional.")
        node_ok = True  # Não é crítico

    return py_ok and node_ok


def show_help():
    """Mostra ajuda"""
    cmd = "py" if sys.platform == "win32" else "python3"
    help_text = f"""
Comandos Disponiveis:

INSTALACAO:
  {cmd} tasks.py install        Instala dependencias principais
  {cmd} tasks.py install-dev    Instala dependencias de desenvolvimento

LINTING:
  {cmd} tasks.py lint           Verifica erros de linting
  {cmd} tasks.py lint-fix       Corrige erros automaticamente

FORMATACAO:
  {cmd} tasks.py format         Formata codigo Python
  {cmd} tasks.py format-check   Verifica formatacao sem alterar
  {cmd} tasks.py format-md      Formata arquivos Markdown (opcional)
  {cmd} tasks.py format-all     Formata tudo (Python + Markdown)
  {cmd} tasks.py check-all      Verifica tudo (lint + format)

OUTROS:
  {cmd} tasks.py help            Mostra esta ajuda

NOTA: Prettier (format-md) e opcional e requer pnpm.
      Se nao tiver pnpm, use apenas os comandos Python.

DICA: No Windows, use 'py' em vez de 'python' para melhor compatibilidade.
"""
    print(help_text)


def main():
    """Função principal"""
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].replace("-", "_")

    commands = {
        "install": install,
        "install_dev": install_dev,
        "lint": lint,
        "lint_fix": lint_fix,
        "format": format_code,
        "format_check": format_check,
        "format_md": format_md,
        "format_all": format_all,
        "check_all": check_all,
        "help": show_help,
    }

    func = commands.get(command)
    if func:
        func()
    else:
        print(f"[ERRO] Comando desconhecido: {command}")
        show_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
