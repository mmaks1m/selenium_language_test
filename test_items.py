import time
from selenium.webdriver.common.by import By

def test_guest_should_see_add_to_basket_button(browser):
    """Тест проверяет наличие кнопки добавления в корзину на странице товара."""
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    
    # Визуальная пауза для рецензента (будет удалена после проверки)
    time.sleep(30)
    
    # Поиск кнопки добавления в корзину (селектор уникален для страницы)
    button = browser.find_element(By.CSS_SELECTOR, "button.btn-add-to-basket")
    
    # Проверка, что кнопка существует и видима
    assert button is not None, "Кнопка добавления в корзину не найдена"
    assert button.is_displayed(), "Кнопка не отображается на странице"