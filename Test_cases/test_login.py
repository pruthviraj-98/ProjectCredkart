import time

import allure
import pytest
from allure_commons.types import AttachmentType

from pagobjects.login import login
from utilities.readproperties import Readconfig
from utilities.logger import LogGenerator


class Test_login:
    url = Readconfig.geturl()
    Email_Address = Readconfig.getEmail_Address()
    Password = Readconfig.getPassword()
    Logs = LogGenerator.loggen()


    @allure.description("This test case verifying login functionlity of the application")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login(self,setup,):
        self.driver = setup
        self.lp = login(self.driver)
        self.Logs.info("going to url")
        time.sleep(2)
        self.driver.get(self.url)
        self.Logs.info("click on login Button")
        self.lp.click_on_login_button()
        self.Logs.info("Entering Email Address-->"+ self.Email_Address)
        self.lp.Enter_email(self.Email_Address)
        self.Logs.info("Entering Password--->"+str(self.Password))
        self.lp.Enter_password(self.Password)
        self.Logs.info("click on submit button")
        self.lp.click_on_submit()

        self.Logs.info("validate login status")
        if self.lp.verify_login_status() == True:
            self.Logs.info("Test case 001 is Passed")
            self.Logs.info("Capturing screen shot")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_pass.png")
            assert True

        else:
            self.Logs.info("Test case_001 Failed")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_Fail.png")
            assert False
