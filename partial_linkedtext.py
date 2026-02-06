# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# c_driver=webdriver.Chrome(opts)
# c_driver.get("https://www.facebook.com/r.php?entry_point=login")
# c_driver.find_element('css selector','name="firstname"').send_keys("sanjay")
# # c_driver.get("https://www.kushals.com/")
# # time.sleep(2)
# # c_driver.find_element("partial link text","Bangles").click()
# # time.sleep(2)
# # c_driver.find_element("partial link text","92.5 Silver").click()
# # time.sleep(2)




# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# c_driver=webdriver.Chrome(opts)
# c_driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
# c_driver.find_element('xpath','(//a[contains(text(),"Books")])[3]').click()
# time.sleep(2)
import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
# driver.get(r'C:\Users\Swarnalatha\PycharmProjects\selenium_training\files\demo.html')
# time.sleep(2)
# driver.find_element('xpath', '//td[text()="Ruby"]/..//input[@name="download"]').click()

# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
# driver.get(r'https://www.myntra.com/')
# time.sleep(2)
# popular_searches=driver.find_elements('xpath','//div[@class="desktop-pSearchlinks"]/a')
# for element in popular_searches:
#     print(element.text)



# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
# driver.get(r'https://www.myntra.com/')
# time.sleep(2)
# driver.find_element('xpath','//input[@class="desktop-searchBar"]').send_keys("Adidas original shoes")
# time.sleep(2)
# driver.find_element("xpath",'//a[@class="desktop-submit"]').click()
# time.sleep(2)
# name=driver.find_elements("xpath",'//ul[@class="results-base"]//h4')
# price = driver.find_elements("xpath",'//ul[@class="results-base"]//span')
# for n,p in zip(name,price):
#     print(n.text,p.text)

#-----------------------------------------------------------------
import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(opts)
driver.get(r'https://www.myntra.com/')
time.sleep(2)
colors=driver.find_elements('xpath','//div[@class="vertical-filters-filters"]/ul')
for color in colors:
    print(color.text)








