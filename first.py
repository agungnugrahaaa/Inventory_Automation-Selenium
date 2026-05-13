from selenium import webdriver
from selenium.webdriver.common.by import By

class TestLogin:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.driver.get("http://localhost:3000/")

    def teardown_method(self):
        self.driver.quit()

    # TC 01 VALID LOGIN
    def test_valid_login(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500160")
        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU789")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        title_akun = self.driver.find_element(By.XPATH, "//span[text()='Nugraha']")
        button_logout = self.driver.find_element(By.XPATH, "//button[text()='Logout']")

        assert title_akun.is_displayed() is True
        assert button_logout.is_displayed() is True

        button_logout.click()

    # TC 02 INVALID NIP
    def test_invalid_nip(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500161")
        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU789")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_user_not_found = self.driver.find_element(By.ID, "alert")
        assert alert_user_not_found.text == "User not found."

    # TC 03 INVALID PASSWORD
    def test_invalid_password(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500160")
        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU7890")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_invalid_password = self.driver.find_element(By.ID, "alert")
        assert alert_invalid_password.text == "Invalid password."

    # TC 04 INVALID CREDENTIAL
    def test_invalid_account(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500161")
        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU7890")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_user_not_found = self.driver.find_element(By.ID, "alert")
        assert alert_user_not_found.text == "User not found."

    # TC 05 EMPTY PASSWORD
    def test_empty_password(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500161")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_password_required = self.driver.find_element(By.CLASS_NAME, "text-danger")
        assert alert_password_required.text == "Password is required!"

    # TC 06 EMPTY NIP
    def test_empty_nip(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU789")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_user_not_found = self.driver.find_element(By.CLASS_NAME, "text-danger")
        assert alert_user_not_found.text == "NIP is required!"

    # TC 07 NIP MORE 12 CHAR
    def test_nip_more_char(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("2018435001601")
        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU789")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_nip_less_char = self.driver.find_element(By.CLASS_NAME, "text-danger")
        assert alert_nip_less_char.text == "NIP harus dibawah 12 karakter."

    # TC 08 NIP WITH UNIQUE CHAR
    def test_uniq_char_nip(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500160")
        self.driver.find_element(By.ID, "password_hash").send_keys("adminKU789")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        button_logout = self.driver.find_element(By.XPATH, "//button[text()='Logout']")
        assert button_logout.is_displayed() is True
        button_logout.click()

    # TC 09 PASSWORD WITH UNIQUE CHAR
    def test_uniq_char_password(self):
        title_login = self.driver.find_element(By.XPATH, "//h2[text()='Login']")
        assert title_login.is_displayed() is True

        self.driver.find_element(By.ID, "nip").send_keys("201843500160")
        self.driver.find_element(By.ID, "password_hash").send_keys("@ad+minKU_789=0")
        self.driver.find_element(By.XPATH, "//button[text()='Login']").click()

        alert_invalid_password = self.driver.find_element(By.ID, "alert")
        assert alert_invalid_password.text == "Invalid password."
