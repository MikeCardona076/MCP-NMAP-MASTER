import nmap
from colorama import Fore, Back, Style

class MikeNmap():
    def __init__(self, host: str):
        super().__init__()
        self.nm = nmap.PortScanner()
        self.host = host


    def scan_all_hosts(self):
        return self.nm.all_hosts()


    def state_mike(self):
        print(Fore.RED + 'some red text')
        print(Back.GREEN + 'and with a green background')
        print(Style.DIM + 'and in dim text')
        print(Style.RESET_ALL)