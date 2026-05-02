import logging
from colorama import Fore, Style

logging.basicConfig(level=logging.ERROR)

class CustomFormatter(logging.Formatter):
    FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    COLORS = {
        'DEBUG': Fore.BLUE,
        'INFO': Fore.WHITE,
        'WARNING': Fore.YELLOW,
        'ERROR': Fore.RED
    }
    
    def format(self, record):
        msg = super().format(record)
        levelname = record.levelname
        if not levelname in self.COLORS:
            return msg
        
        color = self.COLORS.get(levelname, Fore.RESET)
        return f"{color}{self.FORMAT % record._asdict()}{Style.RESET_ALL}"
        
logger = logging.getLogger('zen')
handler = logging.StreamHandler()
formatter = CustomFormatter(fmt=CustomFormatter.FORMAT)
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.DEBUG)
