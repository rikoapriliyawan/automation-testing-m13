import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from utils import config
from utils.health_check import wait_for_app


@pytest.fixture(scope="session", autouse=True)
def app_siap():
    """Health check sekali di awal sesi: hentikan test bila aplikasi down."""
    if not wait_for_app(config.BASE_URL):
        pytest.exit(f"Aplikasi uji tidak dapat diakses: {config.BASE_URL}", returncode=2)


@pytest.fixture
def driver():
    if config.BROWSER == "firefox":
        opts = FirefoxOptions()
        if config.HEADLESS:
            opts.add_argument("-headless")
        drv = webdriver.Firefox(options=opts)
    else:
        opts = ChromeOptions()
        if config.HEADLESS:
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--window-size=1920,1080")
        drv = webdriver.Chrome(options=opts)
    yield drv
    drv.quit()
