# 📊 Sistema de Métodos Numéricos

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Architecture](https://img.shields.io/badge/Clean%20Architecture-Implemented-success)
![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-orange)
![License](https://img.shields.io/badge/License-MIT-green)

Sistema desenvolvido para estudo, aplicação e visualização de Métodos Numéricos, utilizando Python e princípios de Clean Architecture.

O projeto foi criado com foco educacional, permitindo compreender tanto os resultados quanto as etapas internas dos algoritmos.

---

# 🖥️ Visualização do Projeto

> Video aqui

## Página Inicial

![Home](docs/imagens/home.png)

## Métodos de Equações Não Lineares

![Root Finding](docs/imagens/root-finding.png)

## Sistemas Lineares

![Linear Systems](docs/imagens/linear-systems.png)

## Conversão de Bases

![Base Conversion](docs/imagens/base-conversion.png)

---

# 🚀 Funcionalidades

## Equações Não Lineares

* Método da Bisseção
* Método de Newton-Raphson
* Método das Secantes
* Método do Ponto Fixo

## Sistemas Lineares

* Eliminação de Gauss
* Decomposição LU

## Interpolação

* Interpolação de Lagrange
* Interpolação de Newton
* Diferenças Divididas

## Ferramentas Complementares

* Conversão de Bases (2 a 32)
* Representação em Ponto Flutuante
* Cálculo de Erro Absoluto
* Cálculo de Erro Relativo
* Análise de Arredondamento
* Análise de Truncamento

---

# 📂 Estrutura do Projeto

```text
metodos_numericos_clean_architecture/

├── src/
│   ├── domain/
│   │   ├── root_finding/
│   │   │   ├── bisection/
│   │   │   ├── newton_raphson/
│   │   │   ├── secant/
│   │   │   └── fixed_point/
│   │   │
│   │   ├── linear_systems/
│   │   │   ├── gaussian_elimination/
│   │   │   └── lu_decomposition/
│   │   │
│   │   ├── interpolation/
│   │   │   ├── lagrange/
│   │   │   └── newton_formula/
│   │   │
│   │   ├── base_conversion/
│   │   └── errors/
│   │
│   ├── application/
│   └── interface/
│
├── web/
│   ├── css/
│   └── js/
│
├── docs/
├── tests/
└── requirements.txt
```

---

# 🏛️ Arquitetura

O projeto segue princípios de Clean Architecture:

* Domain Layer

  * Regras de negócio
  * Métodos numéricos
  * Conversão de bases
  * Erros numéricos

* Application Layer

  * Casos de uso

* Interface Layer

  * CLI
  * Interface Web

Essa organização facilita manutenção, testes e expansão futura.

---

# ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/JhonataFontoura/Algebra-linear
```

Entre na pasta:

```bash
cd metodos_numericos_clean_architecture
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute:

```bash
python src/interface/cli/main.py
```

---

# 📚 Aplicações

* Métodos Numéricos
* Matemática Computacional
* Engenharia
* Ciência da Computação
* Estudos Acadêmicos
* Preparação para Provas

---

# 🔮 Melhorias Futuras

* Interface Web Completa
* Gráficos Interativos
* Exportação para PDF
* Histórico de Cálculos
* Mais Métodos Iterativos
* Sistema de Exercícios Resolvidos
* Modo Escuro Avançado

---

# 👨‍💻 Autor

**Jhonata Fontoura Nunes**

Estudante de Ciência da Computação

Interesses:

* Inteligência Artificial
* Matemática Computacional
* Desenvolvimento de Software
* Métodos Numéricos
* Arquitetura de Software
