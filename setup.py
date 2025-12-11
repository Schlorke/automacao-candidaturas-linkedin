"""
Setup script para instalação do projeto
"""

from setuptools import find_packages, setup

# Lê o README para usar como long_description
try:
    with open("README.md", encoding="utf-8") as fh:
        long_description = fh.read()
except FileNotFoundError:
    long_description = "Sistema de automação de candidaturas LinkedIn"

setup(
    name="automacao-candidaturas-linkedin",
    version="1.0.0",
    author="Harry Schlorke",
    description="Sistema inteligente para análise e automação de candidaturas em vagas remotas no LinkedIn",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/seu-usuario/automacao-candidaturas-linkedin",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.11",
    install_requires=[
        "selenium>=4.15.0",
        "webdriver-manager>=4.0.0",
        "PyPDF2>=3.0.0",
        "pdfplumber>=0.10.0",
    ],
    extras_require={
        "dev": [
            "ruff>=0.1.0",
            "black>=23.0.0",
        ],
    },
)
