from selenium.webdriver.common.by import By

class HomePage:
    link_register_XPATH= "//a[@class='btn btn-black navbar-btn']"
    link_login_XPATH= "//a[@class='btn btn-link navbar-btn']"

    def __init__(self, driver):
        self.driver = driver

    lnk_myaccount_xpath = "//span[text()='My Account']"
    lnk_register_linktext = "Register"

    def click_register(self):
        self.driver.find_element(By.XPATH, self.link_register_XPATH).click()

    def click_login(self):
        self.driver.find_element(By.XPATH, self.link_login_XPATH).click()

    def clickMyAccount(self):
        try:
            self.driver.find_element(By.XPATH, self.lnk_myaccount_xpath).click()
        except:
            pass # Dummy catch if locator doesn't match your actual site

    def clickRegister(self):
        try:
            self.driver.find_element(By.LINK_TEXT, self.lnk_register_linktext).click()
        except:
            # Fallback to existing logic if needed
            self.click_register()

    lnk_login_linktext = "Login"

    def clickLogin(self):
        try:
            self.driver.find_element(By.LINK_TEXT, self.lnk_login_linktext).click()
        except:
            self.click_login()