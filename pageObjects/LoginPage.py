from selenium.webdriver.common.by import By

class LoginPage:
    txt_email_XPATH = "//input[@id='input-email']"
    txt_password_XPATH = "//input[@id='input-password']"
    btn_login_XPATH = "//input[@value='Login']"
    text_msg_conf_XPATH = "//h2[normalize-space()='My Account']"
    
    def __init__(self, driver):
        self.driver = driver

    def setEmail(self, email):
        ele = self.driver.find_element(By.XPATH, self.txt_email_XPATH)
        ele.clear()
        ele.send_keys(email)

    def setPassword(self, pwd):
        ele = self.driver.find_element(By.XPATH, self.txt_password_XPATH)
        ele.clear()
        ele.send_keys(pwd)

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.btn_login_XPATH).click()

    def getconfirmationmsg(self):
        try:
            return self.driver.find_element(By.XPATH, self.text_msg_conf_XPATH).text
        except:
            return None

    def isMyAccountPageExists(self):
        try:
            return self.driver.find_element(By.XPATH, self.text_msg_conf_XPATH).is_displayed()
        except:
            return False