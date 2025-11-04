import time

import allure
import pytest
from allure_commons.types import AttachmentType

from pagobjects.login import login
from pagobjects.order_Amount import order_amount
from utilities.readproperties import Readconfig
from utilities.logger import LogGenerator


class Test_order_amount:
    url = Readconfig.geturl()
    Email_Address = Readconfig.getEmail_Address()
    Password = Readconfig.getPassword()
    Logs = LogGenerator.loggen()



    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("This functionality verifying order amount of the application")
    def test_order_amount(self,setup):
        self.driver = setup
        self.lp = login(self.driver)
        self.Logs.info("Going to url")
        self.driver.get(self.url)
        self.Logs.info("click on login Button")
        self.lp.click_on_login_button()
        self.Logs.info("click on login Button")
        self.lp.Enter_email(self.Email_Address)
        self.Logs.info("Entering password--->"+str(self.Password))
        self.lp.Enter_password(self.Password)
        self.Logs.info("click on submit button")
        self.lp.click_on_submit()

        self.Logs.info("validating login Status")
        if self.lp.verify_login_status() == True:
            self.Logs.info("capture Pass screen shot")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_pass.png")
            assert True

        else:
            self.Logs.info("capture Failed Screen shot ")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verify_login_status_Fail.png")
            assert False

        self.Logs.info("Validating order amount")
        self.VA = order_amount(self.driver)
        self.Logs.info("clicking on Applemackbook")
        self.VA.click_on_applemackbook()
        self.Logs.info("clicking on add to cart")
        self.VA.click_on_add_To_cart()
        self.Logs.info("select product quantity")
        self.VA.select_quantity(product=1,quantity=1)
        self.Logs.info("clicking on continue shopping")
        time.sleep(2)
        self.VA.click_on_continue_shopping()
        self.Logs.info("clicking on appleidea pad retina")
        self.VA.click_on_appleidea_pad_retina()
        self.Logs.info("clicking on add to cart button")
        self.VA.click_on_add_To_cart()
        self.Logs.info("selecting 2nd product quantity")
        self.VA.select_quantity(product=2,quantity=2)
        self.Logs.info("clicking on continue shoping")
        time.sleep(2)
        self.VA.click_on_continue_shopping()
        self.Logs.info("clicking on headphone")
        self.VA.click_on_headphone()
        self.Logs.info("clicking on add to cart")
        self.VA.click_on_add_To_cart()
        self.Logs.info("selecting 3rd product quantity")
        self.VA.select_quantity(product=3,quantity=3)
        time.sleep(2)
        self.Logs.info("validating order amount")
        if self.VA.verfy_order_amount() == "Total is Matched":
            self.Logs.info("Test case 002  Pass")
            self.Logs.info("capture screen shot")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verfy_order_amount_pass.png")
            print("Test case 002 is pass")
            assert True

        else:
            self.Logs.info("Test case 002 Fail")
            self.Logs.info("Capture screen shot")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\verfy_order_amount_Fail.png")
            print("Test case 002 is failed")
            assert False



