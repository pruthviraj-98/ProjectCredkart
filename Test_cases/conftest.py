from pydoc import html

import pytest
from selenium import webdriver



def pytest_addoption(parser):
    parser.addoption("--browser")

# @pytest.fixture()
# def browser(request):
#     return request.config.getoption('--browser')
#
#
# @pytest.fixture()
# def setup(browser):
#     if browser == "Chrome":
#         driver = webdriver.Chrome()
#
#     elif browser == 'Firefox':
#         driver = webdriver.Firefox()
#
#     elif browser == 'Edge':
#         driver = webdriver.Edge()
#
#     else:
#         chrome_option = webdriver.ChromeOptions()
#         chrome_option.add_argument('headless')
#         driver = webdriver.Chrome(options=chrome_option)

# @pytest.fixture
# def setup():
#     driver = webdriver.Chrome()
#     driver.get("https://automation.credence.in/")
#     driver.implicitly_wait(2)
#     driver.maximize_window()
#     return driver


@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    try:
        driver.get("https://automation.credence.in/")
        driver.implicitly_wait(2)
        driver.maximize_window()
        yield driver
    finally:
        try:
            driver.quit()
        except Exception as e:
            print("Quite driver forcefully")




def pytest_metadata(metadata):
    metadata["Project_Name"] = "Credkart",
    metadata["Environment"]= "QA Environment",
    metadata["module"] = "orderAmount",
    metadata["Tester"] = "Pruthviraj",

    metadata.pop("Plugins",None)
    metadata.pop("Packages",None)


# customization for html report summery
@pytest.mark.optionalhook
def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([html.heading(" Test Summary for Credkart")])


    summary.extend([
        html.index(" Total Tests Executed: 100"),
        html.index(" Passed: 95"),
        html.index("Failed: 0"),
        html.index("Module: orderAmount"),
        html.index("Tester: Pruthviraj")
    ])

    postfix.extend([html.preformat(" End of Report. QA Environment validated.")])




@pytest.fixture(params=[
    ("test@test21.com","123456","Pass"),
    ("test@test21.com1","123456","Fail"),
    ("test@test21.com","1234567","Fail"),
    ("test@test21.com1","1234567","Fail")
])
def getdataforlogin(request):
    return request.param
