# 🧪 Portfólio de QA. Testes Automatizados com Playwright + Python.


![Testes](https://github.com/JosevelQA/QA-Portifolio/actions/workflows/tests.yml/badge.svg)



Repositório criado para praticar e demonstrar minhas habilidades em automação de testes. Aqui eu testo o fluxo de *login* e *carrinho de compras* de um site de e-commerce fictício, cobrindo cenários de sucesso e de erro.

## 🖥️ Site testado

Os testes rodam contra o [Sauce Demo](https://www.saucedemo.com/), site oficial da Sauce Labs feito especialmente para prática de automação.

## 🛠️ Tecnologias

- *Python*
- *Selenium WebDriver* — automação do navegador
- *Pytest* — execução e organização dos testes
- *GitHub Actions* — roda os testes automaticamente a cada push

## ✅ O que está sendo testado

| # | Caso de teste | Tipo |
|---|---|---|
| CT01 | Login com usuário e senha válidos | Positivo |
| CT02 | Login com usuário bloqueado | Negativo |
| CT03 | Login com senha inválida | Negativo |
| CT04 | Login sem preencher usuário | Validação |
| CT05 | Adicionar produto ao carrinho | Positivo |
| CT06 | Remover produto do carrinho | Positivo |
| CT07 | Acessar carrinho vazio | Positivo |

## ▶️ Como rodar na sua máquina

Pré-requisitos: [Python 3.10+](https://www.python.org/downloads/) instalado e o *Google Chrome*.

```bash
# 1. Clonar o repositório
git clone https://github.com/SEU-USUARIO/portfolio-garantia-qualidade.git
cd portfolio-garantia-qualidade

# 2. Criar um ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Rodar os testes
pytest -v


AUTOR:
    "jOSEVEL ALVES SILVA"