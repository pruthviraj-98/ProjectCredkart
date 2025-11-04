import allure
import pytest
from allure_commons.types import AttachmentType

from pagobjects.login import login
from utilities.readproperties import Readconfig
from utilities.logger import LogGenerator


class Test_login_params:
    url = Readconfig.geturl()
    Email_Address = Readconfig.getEmail_Address()
    Password = Readconfig.getPassword()
    Logs = LogGenerator.loggen()



    @allure.id(allure.id(452012))
    def test_login_params(self,setup,getdataforlogin):
        self.driver = setup
        self.lp = login(self.driver)
        self.Logs.info("going to url")
        self.driver.get(self.url)
        self.Logs.info("click on login button")
        self.lp.click_on_login_button()
        # self.lp.Enter_email(self.Email_Address)
        self.Logs.info("Entering Email_address-->"+ self.Email_Address)
        self.lp.Enter_email(getdataforlogin[0])
        self.Logs.info("Entering password--->"+str(self.Password))
        # self.lp.Enter_password(self.Password)
        self.lp.Enter_password(getdataforlogin[1])
        self.Logs.info("click on submit button")
        self.lp.click_on_submit()

        self.Logs.info("validating login status")
        if self.lp.verify_login_status() == True:
            if getdataforlogin[2] == "Pass":
                self.Logs.info("caputred screen shots")
                self.Logs.info("Test case 004 is Passed")
                allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
                self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_pass.png")
                assert True

            elif getdataforlogin[2] == "Fail":
                self.Logs.info("Test case 004 is Failed ")
                allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
                self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_Fail.png")
                assert False

        else:
            if getdataforlogin[2] == "Pass":
                self.Logs.info("Test case 004 is Failed")
                allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
                self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_pass.png")
                assert False

            elif getdataforlogin[2] == "Fail":
                self.Logs.info("Test case 004 is passed")
                allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
                self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_Fail.png")
                assert True
