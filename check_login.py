from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(10)
driver.get("https://tutorialsninja.com/demo/")
driver.maximize_window()

hp = HomePage(driver)
hp.clickMyAccount()
hp.clickLogin()

lp = LoginPage(driver)
lp.setEmail("pavanoltraining@gmail.com")
lp.setPassword("test@123")
lp.clickLogin()

time.sleep(3)
targetpage = lp.isMyAccountPageExists()
print("TARGET PAGE EXISTS:", targetpage)

driver.quit()
