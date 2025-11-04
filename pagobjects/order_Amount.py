from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class order_amount:

    Text_click_on_applemackbook_XPATH = (By.XPATH,"//h3[normalize-space()='Apple Macbook Pro']")
    Text_click_on_add_to_cart_XPATH =(By.XPATH,"//input[@value='Add to Cart']")
    Text_click_on_continue_shoping_XPATH =(By.XPATH,"//a[@class='btn btn-primary btn-lg']")
    Text_click_on_apple_idea_pad_retina_XPATH =(By.XPATH,"//h3[normalize-space()='Apple iPad Retina']")
    Text_click_on_Headphone_XPATH = (By.XPATH,"//h3[normalize-space()='Headphones']")






    def __init__(self,driver):
        self.driver = driver


    def click_on_applemackbook(self):
        self.driver.find_element(*order_amount.Text_click_on_applemackbook_XPATH).click()

    def click_on_add_To_cart(self):
        self.driver.find_element(*order_amount.Text_click_on_add_to_cart_XPATH).click()

    def click_on_continue_shopping(self):
        self.driver.find_element(*order_amount.Text_click_on_continue_shoping_XPATH).click()


    def click_on_appleidea_pad_retina(self):
        self.driver.find_element(*order_amount.Text_click_on_apple_idea_pad_retina_XPATH).click()

    def click_on_headphone(self):
        self.driver.find_element(*order_amount.Text_click_on_Headphone_XPATH).click()

    def select_quantity(self,product,quantity):
        if product == 1:
            dropdwon = self.driver.find_element(By.XPATH,"//tbody/tr[1]/td[3]/select[1]")
            Select(dropdwon).select_by_index(quantity)
        elif product == 2:
            dropdown2 = self.driver.find_element(By.XPATH,"//tbody/tr[2]/td[3]/select[1]")
            Select(dropdown2).select_by_index(quantity)
        elif product == 3:
            dropdown3 =  self.driver.find_element(By.XPATH,"//tbody/tr[3]/td[3]/select[1]")
            Select(dropdown3).select_by_index(quantity)
        else:
            raise ValueError



    def verfy_order_amount(self):
        l = len(self.driver.find_elements(By.CSS_SELECTOR,"tbody tr"))
        # print(l)

        price_list=[]
        for r in range(1, l-2):
            Var = self.driver.find_element(By.CSS_SELECTOR,"tbody tr:nth-child(" + str(r) + ") td:nth-child(4)").text
            product_price = (Var[1:])
            price_list.append(float(product_price))

        # print(price_list)
        var2 =  sum(price_list)
        Expected_SubTotal  = round(var2,2)
        # print(Expected_SubTotal)
        Expected_Tax = round((Expected_SubTotal * 0.13),2)
        # print(Expected_Tax)
        Expected_Total = Expected_Tax + Expected_SubTotal
        # print(Expected_Total)

        Amount_List = []
        for r in range(l - 2, l + 1):
            Var = self.driver.find_element(By.CSS_SELECTOR, "tbody tr:nth-child(" + str(r) + ") td:nth-child(4)").text
            # print(Var)
            var2 = (Var[1:])
            Amounts = var2.replace(',', '')
            # Amount_List.append(Amounts)
            Amount_List.append(float(Amounts))

        # print(Amount_List)
        Actual_Subtotal = Amount_List[0]
        # print(Actual_Subtotal)
        Actual_Tax = Amount_List[1]
        # print(Actual_Tax)
        Actual_Total = Amount_List[2]
        # print(Actual_Total)
        print("Expected_Subtotal"+str(Expected_SubTotal))
        print("Actual_Total"+str(Actual_Total))
        print("Expected_Tax"+str(Expected_Tax))
        print("Actual_Tax"+str(Actual_Tax))
        print("Expected_Total"+str(Expected_Total))
        print("Actual_Total"+str(Actual_Total))

        if Expected_SubTotal == Actual_Subtotal and Expected_Tax == Actual_Tax and Expected_Total == Actual_Total:
            return "Total is Matched"

        else:
            return "Total is not matached"

















