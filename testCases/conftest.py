import os

import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from datetime import datetime

@pytest.fixture()
def setup(browser):
    if browser == 'edge':
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
        print("Launching Edge browser.........")
    elif browser == 'firefox':
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        print("Launching firefox browser.........")
    else:
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        print("Launching chrome browser.........")
    return driver


def pytest_addoption(parser):    # This will get the value from CLI /hooks
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):  # This will return the Browser value to setup method
    return request.config.getoption("--browser")

########### pytest HTML Report ################


# It is hook for Adding Environment info to HTML Report
# Note: In pytest-metadata >= 3.0.0, we use pytest_metadata hook directly instead of config._metadata


# It is hook for modify Environment info to HTML Report
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)
    metadata['Project Name'] = 'Opencart'
    metadata['Module Name'] = 'CustRegistration'
    metadata['Tester'] = 'Pavan'

#Specifying report folder location and save report with timestamp
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    # Ensure reports directory exists to avoid errors
    reports_dir = os.path.abspath(os.path.join(os.curdir, "reports"))
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
    config.option.htmlpath = os.path.join(reports_dir, datetime.now().strftime("%d-%m-%Y %H-%M-%S") + ".html")

