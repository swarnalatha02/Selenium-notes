import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opts)
driver.get("https://demowebshop.tricentis.com/")
time.sleep(2)
parent_handle=driver.current_window_handle
driver.find_element('xpath','//a[text()="YouTube"]').click()
time.sleep(2)
def handle_window():
    return driver.window_handles
for handle in handle_window():
    driver.switch_to.window(handle)
    if 'youtube' in driver.current_url:
        driver.find_element('xpath','//input[@name="search_query"]').send_keys("selenium classes")
        time.sleep(2)
