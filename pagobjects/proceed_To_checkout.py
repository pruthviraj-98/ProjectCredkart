
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import element_to_be_clickable, presence_of_element_located
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select


class ordered_placed:

    click_On_Procced_To_Check_Out_XPATH=(By.XPATH,"//a[@class='btn btn-success btn-lg']")
    Enter_First_Name_XPATH = (By.XPATH, "//input[@id='first_name']")
    Enter_LastName_XPATH = (By.XPATH, "//input[@id='last_name']")
    Enter_Mob_NO_XPATH = (By.XPATH, "//input[@id='phone']")
    Enter_address_XPATH = (By.XPATH, "//textarea[@id='address']")
    Enter_ZIP_Code_XPATH = (By.XPATH, "//input[@id='zip']")
    Enter_city_By_Index_XPATH = (By.XPATH, "//select[@id='state']")
    # Enter Card Details
    Enter_Owner_Name_XPATH = (By.XPATH, "//input[@id='owner']")
    Enter_CVV_XPATH = (By.XPATH, "//input[@id='cvv']")
    Enter_Card_Number_XPATH_1= (By.XPATH, "//input[@id='cardNumber']")
    Enter_Card_Number_XPATH_2= (By.XPATH, "//input[@id='cardNumber']")
    Enter_Card_Number_XPATH_3= (By.XPATH, "//input[@id='cardNumber']")
    Enter_Card_Number_XPATH_4= (By.XPATH, "//input[@id='cardNumber']")
    Enter_EXPIRY_year_By_Index_XPATH = (By.XPATH, "//select[@id='exp_year']")
    Enter_Expiry_Month_XPATH = (By.XPATH, "//select[@id='exp_month']")
    Click_On_Continue_To_checkout_XPATH = (By.XPATH, "//button[@id='confirm-purchase']")
    validate_order_placed_sucessfully_XPATH=(By.XPATH,"//h1[normalize-space()='Thank you.']")

    def __init__(self, driver):
        self.driver = driver


    def click_On_Proced_To_checkout(self):
        self.driver.find_element(*ordered_placed.click_On_Procced_To_Check_Out_XPATH).click()

    def Enter_first_name(self,firstname):
        self.driver.find_element(*ordered_placed.Enter_First_Name_XPATH).send_keys(firstname)

    def Enter_last_name(self,lastname):
        self.driver.find_element(*ordered_placed.Enter_LastName_XPATH).send_keys(lastname)

    def Enter_Mob_no(self,Mob_No):
        self.driver.find_element(*ordered_placed.Enter_Mob_NO_XPATH).send_keys(Mob_No)

    def Enter_address(self,address):
        self.driver.find_element(*ordered_placed.Enter_address_XPATH).send_keys(address)

    def Enter_ZIP(self,ZIP):
        self.driver.find_element(*ordered_placed.Enter_ZIP_Code_XPATH).send_keys(ZIP)

    def Enter_city_By_index(self,City):
        dropdown1=(self.driver.find_element(*ordered_placed.Enter_city_By_Index_XPATH))
        Select(dropdown1).select_by_index(City)

    # ENTER_CARD_DETAILS

    def Enter_Owner_Name(self,ownername):
        self.driver.find_element(*ordered_placed.Enter_Owner_Name_XPATH).send_keys(ownername)

    def Enter_cvv_number(self,cvv):
        self.driver.find_element(*ordered_placed.Enter_CVV_XPATH).send_keys(cvv)

    def Enter_card_number(self,card_number):
        self.driver.find_element(*ordered_placed.Enter_Card_Number_XPATH_1).send_keys(card_number)


    def Enter_Enter_xpiry_year(self,year):
        dropdown2=(self.driver.find_element(*ordered_placed.Enter_EXPIRY_year_By_Index_XPATH))
        Select(dropdown2).select_by_index(year)


    def Enter_Month(self,Month):
        dropdwon3=(self.driver.find_element(*ordered_placed.Enter_Expiry_Month_XPATH))
        Select(dropdwon3).select_by_index(Month)

    def continue_on_checkout(self):
        self.driver.find_element(*ordered_placed.Click_On_Continue_To_checkout_XPATH).click()


    def validate_order_sucessful(self):
        try:
            self.driver.find_element(*ordered_placed.validate_order_placed_sucessfully_XPATH)
            print("ordered place sucessfully")
            return True

        except:
            return False




