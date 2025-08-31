from selenium.webdriver.common.by import By
import time 

class RashifalPage:
    def __init__(self, driver):
        self.driver = driver

    def click_rashifal(self):
        rashifal_tab = self.driver.find_element(By.ID, "rashifal-tab")
        rashifal_tab.click()
        time.sleep(5)  