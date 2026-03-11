import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    """Добавляет опцию командной строки --language."""
    parser.addoption(
        '--language',
        action='store',
        default='en',
        help='Choose language: es, fr, etc.'
    )

@pytest.fixture(scope='function')
def browser(request):
    """Фикстура для запуска браузера Chrome с нужным языком."""
    language = request.config.getoption('language')
    options = Options()
    options.add_argument(f'--lang={language}')
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()