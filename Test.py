# from selenium import webdriver
# from selenium.webdriver.edge.options import Options
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select
# from selenium.webdriver.common.action_chains import ActionChains

# opts = Options()
# opts.add_experimental_option("detach", True)

# driver = webdriver.Edge(options=opts)


# -------------------------------------------------------------
# 1. Open https://www.demowebshop.tricentis.com
# Navigate to Books
# Add first book to cart
# Click Shopping Cart
# Verify the product is present in the cart
# -------------------------------------------------------------

# driver.get("https://demowebshop.tricentis.com")
# driver.maximize_window()

# driver.find_element('xpath','(//a[contains(text(),"Books")])[3]').click()

# driver.find_element('xpath', '//input[@class = "button-2 product-box-add-to-cart-button"]').click()

# time.sleep(5)

# driver.find_element('xpath','//span[text()="Shopping cart"]').click()

# p = driver.find_element('xpath', '//a[@class="product-name"]').text

# print(p)

# time.sleep(5)



# -------------------------------------------------------------
# 2. Open https://www.demowebshop.tricentis.com
# Navigate to Electronics
# Use XPath contains() to locate the Cell Phones category
# Click it
# -------------------------------------------------------------

# driver.find_element('xpath','(//a[contains(text(),"Electronics")])[3]').click()
# driver.find_element('xpath', '//img[@title="Show products in category Cell phones"]').click



# -------------------------------------------------------------
# 3. Open https://the-internet.herokuapp.com/dynamic_loading/1
# Click Start
# Wait until the Hello World text appears
# Print the text
# -------------------------------------------------------------

# driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

# driver.find_element('xpath','//div[@id="start"]/button').click()

# wait = WebDriverWait(driver, 10)
# element = wait.until(EC.visibility_of_element_located('xpath', '//div[@id="finish"]/h4'))



# -------------------------------------------------------------
# 4. Open https://the-internet.herokuapp.com/dynamic_controls
# Click Remove
# Wait until Add button becomes clickable
# Click Add
# -------------------------------------------------------------

# driver.get("https://the-internet.herokuapp.com/dynamic_controls")

# driver.find_element('xpath','//button[text()="Remove"]').click()

# wait = WebDriverWait(driver,10)
# wait.until(EC.element_to_be_clickable((By.XPATH,'//button[text()="Add"]')))
# driver.find_element('xpath','//button[text()="Add"]').click()



# -------------------------------------------------------------
# 5. Open https://demoqa.com/select-menu
# Select "Group 2, option 1" from the Select Value dropdown
# Verify the selected value
# -------------------------------------------------------------

# driver.get("https://demoqa.com/select-menu")
# driver.maximize_window()

# driver.find_element('xpath','//div[text()="Select Value"]').click()

# wait = WebDriverWait(driver,10)
# wait.until(EC.visibility_of_element_located((By.XPATH,'//div[text()="Group 2, option 1"]')))

# driver.find_element('xpath','//div[text()="Group 2, option 1"]').click()

# value = driver.find_element('xpath','//div[contains(@class,"singleValue")]').text

# print(value)



# -------------------------------------------------------------
# 6. Open https://demoqa.com/select-menu
# Scroll to Standard multi select
# Select Volvo, Saab, and Opel
# Print all selected options
# -------------------------------------------------------------

# driver.get("https://demoqa.com/select-menu")
# driver.maximize_window()

# element = driver.find_element(By.ID,"cars")

# driver.execute_script("arguments[0].scrollIntoView();", element)

# select = Select(element)

# select.select_by_visible_text("Volvo")
# select.select_by_visible_text("Saab")
# select.select_by_visible_text("Opel")

# options = select.all_selected_options

# for i in options:
#     print(i.text)



# -------------------------------------------------------------
# 7. Open https://demoqa.com/menu/
# Hover over Main Item 2
# Hover over SUB SUB LIST
# Click Sub Sub Item 1
# -------------------------------------------------------------

# driver.get("https://demoqa.com/menu/")
# driver.maximize_window()

# ac = ActionChains(driver)

# main2 = driver.find_element(By.XPATH,'//a[text()="Main Item 2"]')
# ac.move_to_element(main2).perform()

# wait = WebDriverWait(driver,10)
# subsub = wait.until(EC.visibility_of_element_located((By.XPATH,'//a[text()="SUB SUB LIST »"]')))

# ac.move_to_element(subsub).perform()

# item1 = wait.until(EC.visibility_of_element_located((By.XPATH,'//a[text()="Sub Sub Item 1"]')))
# item1.click()



# -------------------------------------------------------------
# 8. Open https://demoqa.com/droppable
# Drag Drag me element
# Drop it on Drop here
# Verify text changes to Dropped!
# -------------------------------------------------------------

# driver.get("https://demoqa.com/droppable")
# driver.maximize_window()
# time.sleep(3)
# ac = ActionChains(driver)

# src = driver.find_element(By.ID,"draggable")
# dest = driver.find_element(By.ID,"droppable")

# ac.drag_and_drop(src,dest).perform()

# wait = WebDriverWait(driver,10)
# text = wait.until(EC.visibility_of_element_located((By.XPATH,'//div[@id="droppable"]/p')))

# print(text.text)



# -------------------------------------------------------------
# 9. Open https://the-internet.herokuapp.com/javascript_alerts
# Click JS Confirm
# Accept the alert
# Verify result text shows You clicked: Ok
# -------------------------------------------------------------

# driver.get("https://the-internet.herokuapp.com/javascript_alerts")
# driver.maximize_window()

# driver.find_element(By.XPATH,'//button[text()="Click for JS Confirm"]').click()

# wait = WebDriverWait(driver,10)
# alert = wait.until(EC.alert_is_present())

# alert.accept()

# result = driver.find_element(By.ID,"result").text

# print(result)



# -------------------------------------------------------------
# 10. Open https://the-internet.herokuapp.com/upload
# Upload a file from local system
# Click Upload
# Verify uploaded file name
# -------------------------------------------------------------

# driver.get("https://the-internet.herokuapp.com/upload")
# driver.maximize_window()

# driver.find_element(By.ID,"file-upload").send_keys(r"C:\Users\KIIT\Desktop\RESUMES\Resume.pdf")

# driver.find_element(By.ID,"file-submit").click()

# name = driver.find_element(By.ID,"uploaded-files").text

# print(name)



# -------------------------------------------------------------
# 11. Open https://the-internet.herokuapp.com/download
# Download any file
# Verify the file is downloaded in the Downloads folder using Python
# -------------------------------------------------------------




# -------------------------------------------------------------
# 12. Open https://demowebshop.tricentis.com
# Add any two products from Books
# Navigate to Shopping Cart
# Verify total number of products added is 2
# -------------------------------------------------------------

# driver.get("https://demowebshop.tricentis.com")
# driver.maximize_window()

# driver.find_element('xpath','(//a[contains(text(),"Books")])[3]').click()

# driver.find_element('xpath','(//input[@class="button-2 product-box-add-to-cart-button"])[1]').click()
# time.sleep(3)
# driver.find_element('xpath','(//input[@class="button-2 product-box-add-to-cart-button"])[2]').click()
# time.sleep(5)
# driver.find_element('xpath','//span[text()="Shopping cart"]').click()

# items = driver.find_elements('xpath','//table[@class="cart"]/tbody/tr')

# print(len(items))



# -------------------------------------------------------------
# 13. Open https://demowebshop.tricentis.com
# Navigate to Books
# Add all books priced below $20 to cart
# -------------------------------------------------------------





# -------------------------------------------------------------
# 14. Write the steps to read the data from excel
# -------------------------------------------------------------

# pip install xlrd
# import xlrd
# wb = xlrd.open_workbook("data.xlsx")
# sheet = wb.sheet_by_name("Sheet1")
# data = sheet.cell_value(0,0)
# print(data)



# -------------------------------------------------------------
# 15. Write the syntax for the xpath to locate the elements using
# -------------------------------------------------------------

# attributes : //tagname[@attribute='value']
# text : //tagname[text()='value']
# group indexing : (xpath)[index]
# contains : //tagname[contains(@attribute,'value')]






#########################################################################################################

1. Which locator is generally the fastest in Selenium?
2. Which wait is recommended for handling dynamic elements in Selenium?
3. Which Selenium class is used to handle dropdown listboxes?
