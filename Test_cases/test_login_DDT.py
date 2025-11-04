import time

import allure
import pytest
from allure_commons.types import AttachmentType

from pagobjects.login import login
from utilities import xlutiles
from utilities.readproperties import Readconfig
from utilities.logger import LogGenerator


class Test_login:
    url = Readconfig.geturl()
    Email_Address = Readconfig.getEmail_Address()
    Password = Readconfig.getPassword()
    path = "C:\\automation_last_project\\Testdata\\Test_data.xlsx"
    Logs = LogGenerator.loggen()

    @pytest.mark.regression
    @allure.description("This functionlity verify Data driven testing of the application")
    def test_login(self,setup,):
        self.driver = setup
        self.lp = login(self.driver)
        self.Logs.info("Going to url")
        time.sleep(2)
        self.Logs.info("Counting the Number of Rows")
        self.rows = xlutiles.rowcount(self.path,"Sheet1")
        # print(self.rows)
        List =[]
        self.Logs.info("Reading Email adress password and Expected result from file")
        for r in range(2,self.rows+1):
            self.Email_address = xlutiles.readata(self.path,"Sheet1",r,1)
            self.Password = xlutiles.readata(self.path,"Sheet1",r,2)
            self.Expectd_result = xlutiles.readata(self.path,"Sheet1",r,3)
            self.driver.get(self.url)
            self.Logs.info("click on login button")
            self.lp.click_on_login_button()

            self.Logs.info("Entering Email Address-->"+self.Email_Address)
            self.lp.Enter_email(self.Email_address)
            self.Logs.info("Entering Password-->"+str(self.Password))
            self.lp.Enter_password(self.Password)
            self.Logs.info("clicking on submit button")
            self.lp.click_on_submit()

            self.Logs.info("validating login status")
            if self.lp.verify_login_status() == True:
                if self.Expectd_result == "Pass":
                    self.Logs.info("validating Expected result Pass")
                    List.append("Pass")
                    self.Logs.info("Writing data from file")
                    xlutiles.writedata(self.path,"Sheet1",r,4,"Pass")
                    self.Logs.info("clicking on logout button")
                    self.lp.click_on_logout()
                    self.Logs.info("clicking on logout button")
                    self.lp.click_on_logout_2()
                    self.Logs.info("capture screen shot")
                    allure.attach(self.driver.get_screenshot_as_png(),name= "screenshotPass", attachment_type=AttachmentType.PNG)
                    self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_pass.png")


                elif self.Expectd_result == "Fail":
                    self.Logs.info("Validating Expected result Fail")
                    (List.append("Fail"))
                    self.Logs.info("writing data from file")
                    xlutiles.writedata(self.path, "Sheet1", r, 4, "Fail")
                    allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type = AttachmentType.PNG)
                    self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_Fail.png")
                    # assert False
            else:
                List.append("Fail")
                self.Logs.info("writing data from file")
                xlutiles.writedata(self.path, "Sheet1", r, 4, "Fail")
                self.Logs.info("validating Expected result")
                if self.Expectd_result == "Pass":
                    self.Logs.info("capture screen shot")
                    allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
                    self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_Fail.png")
                        # assert False

                elif self.Expectd_result == "Fail":
                    self.Logs.info("validating Expected Result Pass")
                    List.append("Pass")
                    self.Logs.info("writing data from file")
                    xlutiles.writedata(self.path, "Sheet1", r, 4, "Pass")
                    self.Logs.info("Capture Screen Shot")
                    allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
                    self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_pass.png")
        print(List)
