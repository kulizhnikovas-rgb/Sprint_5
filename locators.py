from selenium.webdriver.common.by import By

class RegLocators:
    REG_NAME = (By. NAME, 'name') #поле Имя в регистрации
    REG_EMAIL = (By.XPATH , ".//label[text()='Email']/following-sibling::input") #поле Email в регистрации
    REG_PASSWORD = (By.NAME, 'Пароль') #поле Пароль в регистрации
    REG_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']") #кнопка Зарегистрироваться
    PASSWORD_EROR = (By.XPATH, ".//p[text()='Некорректный пароль']") #ошибка Некорректный пароль
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']") #ссылка Войти в форме регистрации

class LoginLocators:
    EMAIL_INPUT = (By.NAME, 'name') #поле Email в форме Вход
    PASSWORD_INPUT = (By.NAME, 'Пароль') #поле Пароль в форме Вход
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']") #кнока Войти в форме входа
    REG_LINK = (By.XPATH, ".//a[text()='Зарегистрироваться']") #ссылка на регистрацию Зарегистрироваться

class HeaderLocators:
    CONSTRUCTOR_BUTTON = (By. XPATH, ".//p[text()='Конструктор']") #кнопка Конструктор в шапке сайта
    LOGO = (By.CLASS_NAME, "AppHeader_header__logo__2D0X2") #Логотип
    ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']") #кнопка Личный кабинет

class MainLocators:
    GO_TO_LOGIN = (By.XPATH, ".//button[text()='Войти в аккаунт']")  #кнопка Войти в аккаунт на главной странице
    TAB_BUNS = (By.XPATH,".//span[text()='Булки']") #раздел Булки
    TAB_SAUCES = (By.XPATH, ".//span[text()='Соусы']") #раздел Соусы
    TAB_FILLINGS = (By.XPATH, ".//span[text()='Начинки']") #раздел Начинки
    TAB_ACTIVE = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]") #активный раздел

class ForgotPassLocators:
    RETURN_TO_LOGIN_LINK = (By. XPATH, ".//a[text()='Войти']") #ссылка Войти в форме Восстановление 
    
class ProfileLocators:   
    EXIT_BUTTON = (By.XPATH, ".//button[text()='Выход']") #кнопка Выйти в личной кабинете