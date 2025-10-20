from abc import ABC, abstractmethod

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from pkgs.item_locator_service.service import ItemLocation

class IAutomator(ABC):
	driver: WebDriver
	@abstractmethod
	def click(self, elem: WebElement):
		pass
	@abstractmethod
	def find(self, item: ItemLocation) -> WebElement | None:
		"""
		implement multi find element algorithms strategy
		"""
		pass
	@abstractmethod
	def find_all(self, item: ItemLocation) -> list[WebElement]:
		pass
	@abstractmethod
	def go_to(self, link: str) -> None:
		pass
	@abstractmethod
	def dump_content(self) -> str:
		pass

class SeleniumAutomator(IAutomator):
	driver: WebDriver # selenium webdriver | not abstract away in IAutomator yet
	def click(self, elem: WebElement):
		elem.click()
	def find(self, item: ItemLocation) -> WebElement:
		return self.driver.find_element(by=item.by,
										value=item.value)
	def find_all(self, item: ItemLocation) -> list[WebElement]:
		return self.driver.find_elements(by=item.by,
										 value=item.value)
	def go_to(self, link: str) -> None:
		if link == "":
			raise Exception("No link provided")
		self.driver.get(link)
	def dump_content(self) -> str:
		return self.driver.page_source

