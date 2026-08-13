"""
Casos de teste do carrinho de compras do Sauce Demo.
"""

URL = "https://www.saucedemo.com/"


def fazer_login(page, usuario="standard_user", senha="secret_sauce"):
    page.goto(URL)
    page.fill("#user-name", usuario)
    page.fill("#password", senha)
    page.click("#login-button")


def test_adicionar_produto_ao_carrinho_deve_atualizar_contador(page):
    """CT05 - Adicionar um produto deve exibir '1' no ícone do carrinho."""
    fazer_login(page)

    page.click("#add-to-cart-sauce-labs-backpack")
    contador = page.locator(".shopping_cart_badge").text_content()

    assert contador == "1"


def test_remover_produto_do_carrinho_deve_ocultar_contador(page):
    """CT06 - Remover o único produto do carrinho deve fazer o contador sumir."""
    fazer_login(page)

    page.click("#add-to-cart-sauce-labs-backpack")
    page.click("#remove-sauce-labs-backpack")

    contadores = page.locator(".shopping_cart_badge")
    assert contadores.count() == 0


def test_carrinho_vazio_ao_acessar_sem_adicionar_produtos(page):
    """CT07 - Ao entrar direto no carrinho sem adicionar nada, ele deve estar vazio."""
    fazer_login(page)

    page.click(".shopping_cart_link")
    itens = page.locator(".cart_item")

    assert itens.count() == 0
    assert "cart.html" in page.url
