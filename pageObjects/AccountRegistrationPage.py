from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class AccountRegistrationPage:

    txt_username_XPATH = "//input[@id='input-username']"
    txt_firstname_XPATH = "//input[@id='input-firstname']"
    txt_lastname_XPATH = "//input[@id='input-lastname']"
    txt_email_XPATH = "//input[@id='input-email']"
    txt_countrydropdown_XPATH = "//select[@id='input-country']"
    txt_password_XPATH = "//input[@id='input-password']"
    btn_submit_XPATH = "//button[@type='submit']"

    def __init__(self, driver):
        self.driver = driver

    def set_username(self, username):
        ele = self.driver.find_element(By.XPATH, self.txt_username_XPATH)
        ele.clear()
        ele.send_keys(username)

    def set_firstname(self, firstname):
        ele = self.driver.find_element(By.XPATH, self.txt_firstname_XPATH)
        ele.clear()
        ele.send_keys(firstname)

    def set_lastname(self, lastname):
        ele = self.driver.find_element(By.XPATH, self.txt_lastname_XPATH)
        ele.clear()
        ele.send_keys(lastname)

    def set_email(self, email):
        ele = self.driver.find_element(By.XPATH, self.txt_email_XPATH)
        ele.clear()
        ele.send_keys(email)

    def set_country(self, country):
        dropdown = Select(self.driver.find_element(By.XPATH, self.txt_countrydropdown_XPATH))
        dropdown.select_by_visible_text(country)

    def set_password(self, password):
        ele = self.driver.find_element(By.XPATH, self.txt_password_XPATH)
        ele.clear()
        ele.send_keys(password)

    def click_submit(self):
        self.driver.find_element(By.XPATH, self.btn_submit_XPATH).click()

    # Methods required by test_001_AccountRegistration.py
    txt_telephone_XPATH = "//input[@id='input-telephone']"
    txt_confpassword_XPATH = "//input[@id='input-confirm']"
    chk_policy_XPATH = "//input[@name='agree']"
    btn_continue_XPATH = "//input[@value='Continue']"
    text_msg_conf_XPATH = "//h1[normalize-space()='Your Account Has Been Created!']"

    def setFirstName(self, fname):
        self.set_firstname(fname)

    def setLastName(self, lname):
        self.set_lastname(lname)

    def setEmail(self, email):
        self.set_email(email)

    def setTelephone(self, tel):
        try:
            ele = self.driver.find_element(By.XPATH, self.txt_telephone_XPATH)
            ele.clear()
            ele.send_keys(tel)
        except:
            pass # Handle differences in OpenCart versions

    def setPassword(self, pwd):
        self.set_password(pwd)

    def setConfirmPassword(self, pwd):
        try:
            ele = self.driver.find_element(By.XPATH, self.txt_confpassword_XPATH)
            ele.clear()
            ele.send_keys(pwd)
        except:
            pass # If not present in DOM

    def setPrivacyPolicy(self):
        try:
            self.driver.find_element(By.XPATH, self.chk_policy_XPATH).click()
        except:
            pass

    def clickContinue(self):
        try:
            self.driver.find_element(By.XPATH, self.btn_continue_XPATH).click()
        except:
            self.click_submit() # Fallback

    def getconfirmationmsg(self):
        try:
            return self.driver.find_element(By.XPATH, self.text_msg_conf_XPATH).text
        except:
            return None