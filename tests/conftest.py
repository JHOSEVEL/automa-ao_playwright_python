import os
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    """
    Cria e configura o navegador (Chrome) antes de cada teste
    e garante que ele seja fechado no final, mesmo se o teste falhar.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=bool(os.environ.get("CI")),
            args=[
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--window-size=1366,768"
            ] if os.environ.get("CI") else []
        )
        
        context = browser.new_context(viewport={"width": 1366, "height": 768})
        page = context.new_page()
        
        yield page
        
        context.close()
        browser.close()