import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(10)
driver.get("https://tutorialsninja.com/demo/")
driver.maximize_window()

hp = HomePage(driver)
hp.clickMyAccount()
hp.clickRegister()

regpage = AccountRegistrationPage(driver)
regpage.setFirstName("Mukul")
regpage.setLastName("Jain")
email = "mukuldemo_2026_01@gmail.com"
password = "password123"

regpage.setEmail(email)
regpage.setTelephone("1234567890")
regpage.setPassword(password)
regpage.setConfirmPassword(password)
regpage.setPrivacyPolicy()
regpage.clickContinue()
time.sleep(2)
print("REGISTERED:", email, password)
driver.quit()
