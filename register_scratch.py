from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
import time

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.implicitly_wait(10)
driver.get("https://tutorialsninja.com/demo/")

hp = HomePage(driver)
hp.clickMyAccount()
hp.clickRegister()

regpage = AccountRegistrationPage(driver)
regpage.setFirstName("Mukul")
regpage.setLastName("Jain")
regpage.setEmail("mukuljaintest2026@gmail.com")
regpage.setTelephone("1234567890")
regpage.setPassword("password123")
regpage.setConfirmPassword("password123")
regpage.setPrivacyPolicy()
regpage.clickContinue()

time.sleep(3)
confmsg = regpage.getconfirmationmsg()
print("Message:", confmsg)

driver.quit()
