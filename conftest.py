import pytest
from playwright.sync_api import sync_playwright

DEFAULT_BASE_URL = "https://qa-practice.netlify.app/"

@pytest.fixture(scope="session")
def browser():
    """Launch Playwright browser once per session"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    """Open a new page for each test"""
    page = browser.new_page()
    yield page
    page.close()
    
@pytest.fixture(scope="session")
def base_url()-> str:
    #return os.getenv("BASE_URL", DEFAULT_BASE)
    return DEFAULT_BASE_URL