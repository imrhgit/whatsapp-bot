from pkgs.automator.automator import SeleniumAutomator
from pkgs.browser_driver.browser_driver import Browser
from pkgs.apps.ipv4_reporter.service import print_ipv4

def main():
	automator = SeleniumAutomator()
	Browser(bd=automator)
	print_ipv4(automator=automator)
	
if __name__ == "__main__":
	main()

