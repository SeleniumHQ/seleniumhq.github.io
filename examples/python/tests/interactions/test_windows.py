import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

url = "https://www.selenium.dev/selenium/web/window_switching_tests/page_with_frame.html"

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_current_window_handle(driver):
    driver.get(url)
    current_handle = driver.current_window_handle
    assert current_handle is not None


def test_switch_to_window(driver):
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    original_window_handle = driver.current_window_handle

    driver.find_element(By.LINK_TEXT, "Open new window").click()
    wait.until(EC.number_of_windows_to_be(2))

    new_window_handle = (set(driver.window_handles) - {original_window_handle}).pop()
    driver.switch_to.window(new_window_handle)
    assert driver.current_window_handle == new_window_handle

def test_close_window(driver):
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    original_window_handle = driver.current_window_handle

    driver.find_element(By.LINK_TEXT, "Open new window").click()
    wait.until(EC.number_of_windows_to_be(2))

    new_window_handle = (set(driver.window_handles) - {original_window_handle}).pop()
    driver.switch_to.window(new_window_handle)

    driver.close()
    driver.switch_to.window(original_window_handle)

    assert driver.current_window_handle == original_window_handle
    assert len(driver.window_handles) == 1

def test_create_new_window(driver):
    # Opens a new tab and switches to new tab
    driver.switch_to.new_window('tab')
    assert driver.title == ""
    # Opens a new window and switches to new window
    driver.switch_to.new_window('window')
    assert driver.title == ""

def test_window_size(driver):
    # Access each dimension individually
    width = driver.get_window_size().get("width")
    height = driver.get_window_size().get("height")

    # Or store the dimensions and query them later
    size = driver.get_window_size()
    width1 = size.get("width")
    height1 = size.get("height")

    assert (width, height) == (width1, height1)

    driver.set_window_size(800, 600)
    driver.set_window_size(1024, 768)

    # Chrome can round the size on scaled displays, and small screens limit the height
    assert driver.get_window_size()["width"] == pytest.approx(1024, abs=5)

def test_window_position(driver):
    # Access each dimension individually
    x = driver.get_window_position().get('x')
    y = driver.get_window_position().get('y')

    # Or store the dimensions and query them later
    position = driver.get_window_position()
    x1 = position.get('x')
    y1 = position.get('y')

    assert (x, y) == (x1, y1)

    driver.set_window_position(100, 100)
    # Move the window to the top left of the primary monitor
    driver.set_window_position(0, 0)

    # The y position can be offset by OS menu bars, such as on macOS
    assert driver.get_window_position().get('x') == 0

@pytest.mark.skipif("sys.platform == 'linux'", reason="Needs a window manager")
def test_maximize_window(driver):
    driver.set_window_size(800, 600)
    original_size = driver.get_window_size()

    driver.maximize_window()

    size = driver.get_window_size()
    assert size["width"] > original_size["width"]
    assert size["height"] > original_size["height"]

@pytest.mark.skipif("sys.platform == 'linux'", reason="Needs a window manager")
def test_minimize_window(driver):
    driver.minimize_window()

    assert driver.execute_script("return document.hidden")

@pytest.mark.skipif("sys.platform == 'linux'", reason="Needs a window manager")
def test_fullscreen_window(driver):
    driver.set_window_size(800, 600)
    original_size = driver.get_window_size()

    driver.fullscreen_window()

    size = driver.get_window_size()
    assert size["width"] > original_size["width"]
    assert size["height"] > original_size["height"]
