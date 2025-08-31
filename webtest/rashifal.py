from selenium.webdriver.common.by import By
import time 

class RashifalPage:
    def __init__(self, driver):
        self.driver = driver
        self.rashifal_tab = self.driver.find_element(By.XPATH, '//*[@id="nav"]/li[9]/a' )
    def click_rashifal(self):

        self.rashifal_tab.click()
        time.sleep(5)  