from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import Options
import time

from homepage import HomePage
from rashifal import RashifalPage
from tula import TulaPage

options = Options()

driver = webdriver.Chrome(options=options)
driver.maximize_window()

home = HomePage(driver)
home.open()

rashifal = RashifalPage(driver)
rashifal.click_rashifal()

tula = TulaPage(driver)
tula.click_tula()
tula.is_tula_visible()  

time.sleep(5)

driver.quit()
