from selenium import webdriver


def launch_browser():

    options = webdriver.ChromeOptions()

    # Attach Selenium to an already-running Chrome
    options.add_experimental_option(
        "debuggerAddress",
        "127.0.0.1:9222"
    )

    driver = webdriver.Chrome(
        options=options
    )

    driver.set_page_load_timeout(30)

    return driver