import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opts)
driver.get("https://www.linkedin.com")
google_frame=driver.find_element('xpath','//iframe[@title="Sign in with Google Button"]')
time.sleep(2)
driver.switch_to.frame(google_frame)
driver.find_element('xpath','//span[text()="Continue with Google"]').click()
driver.switch_to.parent_frame()
time.sleep(2)