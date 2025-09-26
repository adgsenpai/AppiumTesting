import time
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options   # ✅ import options


@pytest.fixture(scope="module")
def driver():
    options = UiAutomator2Options()
    options.set_capability("platformName", "Android")
    options.set_capability("deviceName", "Android Emulator")   # emulator-friendly
    options.set_capability("udid", "emulator-5554")            # exact emulator ID
    options.set_capability("automationName", "UiAutomator2")
    options.set_capability("app", "C:\\Users\\ADGSENPAI\\Code\\AppiumTesting\\app-debug.apk")
    options.set_capability("appPackage", "com.example.adgstudioswebapp")
    options.set_capability("appActivity", ".MainActivity")
    options.set_capability("autoGrantPermissions", True)
    options.set_capability("chromedriverExecutableDir",
                           "C:\\Users\\ADGSENPAI\\Code\\AppiumTesting\\chromedriver-win64")
    options.set_capability("adbExecTimeout", 60000)

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()



def test_webview_title(driver):
    # wait for WebView to load
    time.sleep(5)

    # list contexts
    contexts = driver.contexts
    print("Available contexts:", contexts)

    # switch to WebView
    driver.switch_to.context("WEBVIEW_com.example.adgstudioswebapp")

    # check title
    title = driver.title
    print("Page Title:", title)

    # print all the html content
    html_content = driver.page_source
    print("HTML Content:", html_content)

    assert "ADGSTUDIOS" in title
