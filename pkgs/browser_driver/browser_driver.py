from abc import ABC, abstractmethod
from selenium import webdriver

from pkgs.automator.automator import SeleniumAutomator

class IBrowser(ABC):
	@abstractmethod
	def start_browser(self, bd: SeleniumAutomator):
		pass
	@abstractmethod
	def close_browser(self, bd: SeleniumAutomator):
		pass

class BrowserDriverOptions:
	driver_options: webdriver.FirefoxOptions
	driver_profile: webdriver.FirefoxProfile
	def __init__(self) -> None:
		self._init_options()
	def _init_options(self) -> None:
		self.driver_options = webdriver.FirefoxOptions()
		# set headless
		self.driver_options.add_argument("--headless")
		# set proxy
		self.driver_profile = webdriver.FirefoxProfile()
		self.driver_profile.set_preference('network.proxy.type', 1)
		self.driver_profile.set_preference(
			'network.proxy.socks',
			"localhost"
		)
		self.driver_profile.set_preference(
			'network.proxy.socks_port',
			9150 # must be int, wont use the proxy if str
		)
		self.driver_options.profile = self.driver_profile

class Browser(IBrowser, BrowserDriverOptions):
	def __init__(self, bd: SeleniumAutomator) -> None:
		super().__init__()
		self.start_browser(bd)

	def start_browser(self, bd: SeleniumAutomator):
		bd.driver = webdriver.Firefox(
			options=self.driver_options
		)
		
	def close_browser(self, bd: SeleniumAutomator):
		if bd.driver != None:
			bd.driver.quit()
