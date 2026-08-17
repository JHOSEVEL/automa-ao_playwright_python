"""
Casos de teste da tela de login do Sauce Demo (https://www.saucedemo.com).
Site oficial disponibilizado pela Sauce Labs para prática de automação de testes.
"""

URL = "https://www.saucedemo.com/"


def fazer_login(page, usuario, senha):
    page.goto(URL)
    page.fill("#user-name", usuario)
    page.fill("#password", senha)
    page.click("#login-button")


def test_login_com_credenciais_validas_deve_acessar_produtos(page):
    """CT01 - Login válido deve levar até a página de produtos."""
    fazer_login(page, "standard_user", "secret_sauce")

    titulo = page.locator(".title").text_content()
    assert titulo == "Products"
    assert "inventory.html" in page.url


def test_login_usuario_bloqueado_deve_exibir_erro(page):
    """CT02 - Usuário bloqueado não deve conseguir logar."""
    fazer_login(page, "locked_out_user", "secret_sauce")

    erro = page.locator("[data-test='error']").text_content()
    assert "locked out" in erro.lower()


def test_login_com_senha_invalida_deve_exibir_erro(page):
    """CT03 - Senha incorreta não deve permitir login."""
    fazer_login(page, "standard_user", "senha_errada")

    erro = page.locator("[data-test='error']").text_content()
    assert "do not match" in erro.lower()
    assert "inventory" not in page.url


def test_login_sem_preencher_usuario_deve_exibir_erro(page):
    """CT04 - Campo de usuário é obrigatório."""
    fazer_login(page, "", "secret_sauce")

    erro = page.locator("[data-test='error']").text_content()
    assert "required" in erro.lower()