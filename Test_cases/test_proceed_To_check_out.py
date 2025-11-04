import allure
import pytest
from allure_commons.types import AttachmentType

from pagobjects.login import login
from pagobjects.order_Amount import order_amount
import time

from pagobjects.proceed_To_checkout import ordered_placed
from utilities.readproperties import Readconfig
from utilities.logger import LogGenerator

class Test_proceed_To_check_out:
    url = Readconfig.geturl()
    Email_Address = Readconfig.getEmail_Address()
    Password = Readconfig.getPassword()
    First_Name = Readconfig.getFirst_Name()
    Last_Name = Readconfig.getLast_Name()
    Mobile_No = Readconfig.getMobile_No()
    Address = Readconfig.getAddress()
    Zip_Code = Readconfig.getZIP_CODE()
    Owner_Name = Readconfig.getOwner_Name()
    CVV = Readconfig.getCVV()
    Logs = LogGenerator.loggen()


    def test_proceed_to_check_out(self,setup):
        self.driver = setup
        self.driver.get(self.url)
        self.Logs.info("going To url")
        self.lp = login(self.driver)
        self.Logs.info("clicking on Login Button")
        self.lp.click_on_login_button()
        self.Logs.info("Entering Email adress--->"+ self.Email_Address)
        self.lp.Enter_email(self.Email_Address)
        self.Logs.info("Entering Password-->"+str(self.Password))
        self.lp.Enter_password(self.Password)
        self.Logs.info("clicking on submit Button")
        self.lp.click_on_submit()

        self.Logs.info("Validating order Amount")
        self.VA = order_amount(self.driver)
        self.Logs.info("clicking on applemackbook")
        self.VA.click_on_applemackbook()
        self.Logs.info("click on add to cart")
        self.VA.click_on_add_To_cart()
        self.Logs.info("select 1st product quantity ")
        self.VA.select_quantity(product=1, quantity=1)
        self.Logs.info("click on continue shopping")
        time.sleep(2)
        self.VA.click_on_continue_shopping()
        self.Logs.info("click on apple idea pad retina")
        self.VA.click_on_appleidea_pad_retina()
        self.Logs.info("click on add to cart")
        self.VA.click_on_add_To_cart()
        self.Logs.info("select 2nd product quantity ")
        self.VA.select_quantity(product=2, quantity=2)
        self.Logs.info("clicking on continue shoping")
        time.sleep(2)
        self.VA.click_on_continue_shopping()
        self.Logs.info("click on headphone")
        self.VA.click_on_headphone()
        self.Logs.info("click on add to cart")
        self.VA.click_on_add_To_cart()
        self.Logs.info("select 3rd product quantity")
        self.VA.select_quantity(product=3, quantity=3)

        self.Logs.info("verify order palce")
        self.POC = ordered_placed(self.driver)
        self.Logs.info("clicking on proced to checkout")
        time.sleep(2)
        self.POC.click_On_Proced_To_checkout()
        self.Logs.info("Entering First Name-->"+self.First_Name)
        self.POC.Enter_first_name(self.First_Name)
        self.Logs.info("Entering Last Name-->"+self.Last_Name)
        self.POC.Enter_last_name(self.Last_Name)
        self.Logs.info("Entering Mobile No-->"+self.Mobile_No)
        self.POC.Enter_Mob_no(self.Mobile_No)
        self.Logs.info("Entering Address-->"+self.Address)
        self.POC.Enter_address(self.Address)
        self.Logs.info("Entering zip code-->"+self.Zip_Code)
        self.POC.Enter_ZIP(self.Zip_Code)
        self.Logs.info("Entering city")
        self.POC.Enter_city_By_index(City=5)
        self.Logs.info("Entering owner Name-->"+self.Owner_Name)
        self.POC.Enter_Owner_Name(self.Owner_Name)
        self.Logs.info("Entering CVV No--->"+self.CVV)
        self.POC.Enter_cvv_number(self.CVV)
        self.Logs.info("Entering card Number")
        self.POC.Enter_card_number(4716)
        self.POC.Enter_card_number(1089)
        self.POC.Enter_card_number(9971)
        self.POC.Enter_card_number(6531)
        self.Logs.info("Entering xpiry year")
        self.POC.Enter_Enter_xpiry_year(year=3)
        self.Logs.info("Entering Month")
        self.POC.Enter_Month(Month=3)
        self.Logs.info("clicking on continue to checkout")
        self.POC.continue_on_checkout()

        self.Logs.info("validating order place ")
        if  self.POC.validate_order_sucessful() == True:
            self.Logs.info("Test case 003 Pass")
            self.Logs.info("captured screen shot")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotPass",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot\\validate_order_sucessful_pass.png")
            assert True
        else:
            self.Logs.info("Test case 003 is Fail")
            self.Logs.info("Captured screen shot")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshotFail",attachment_type=AttachmentType.PNG)
            self.driver.save_screenshot("C:\\automation_last_project\\Screenshot.png\\validate_order_sucessful_Fail.png")
            assert False



