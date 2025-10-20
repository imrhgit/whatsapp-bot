from typing import Dict

from selenium.webdriver.common.by import ByType

class ItemLocation:
	by: ByType
	value: str
	def __init__(self, by: ByType, value: str) -> None:
		self.by = by
		self.value = value

class ItemLocator:
	items: Dict[str, ItemLocation]
	def __init__(self, items) -> None:
		self.populate(items)
	def populate(self, items: list):
		for i in items:
			self.items[i["name"]] = ItemLocation(by=i["by"],
												 value=i["value"])
