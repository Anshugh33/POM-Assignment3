from selenium.webdriver.common.by import By
import time

class TulaPage:
    def __init__(self, driver):
        self.driver = driver  
            
    def click_tula(self):
        tula_rashi = self.driver.find_element(By.XPATH, "//h2[contains(text(),'Tula')] | //h2[contains(text(),'तुला')]")
        tula_rashi.click()
        time.sleep(3)  

    def is_tula_visible(self):
        tula_rashi = self.driver.find_element(By.XPATH, "//h2[contains(text(),'Tula')] | //h2[contains(text(),'तुला')]")
        print("Tula rashi is visible ")

