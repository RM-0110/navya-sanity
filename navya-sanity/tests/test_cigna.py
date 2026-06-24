class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    username = (By.ID, "username")
    password = (By.ID, "password")

    def login(self, user, pwd):
        self.driver.get("https://alpha.bestopinions.us")

        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(self.username)
        ).send_keys(user)

        self.driver.find_element(*self.password).send_keys(pwd)

        self.driver.find_element(
            By.XPATH,
            "//span[text()='Login']"
        ).click()