from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import Options
import time

class HomePage:
    URL = "https://www.hamropatro.com/"

    def __init__(self, driver):
        self.driver = driver  

    def open(self):
        self.driver.get(self.URL)
        time.sleep(3)  