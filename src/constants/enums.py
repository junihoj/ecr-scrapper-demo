from enum import Enum

class Website(Enum):
    INDEED = 'indeed'
    KFC = 'kfc'
    JORA= 'jora'
    
    def __str__(self):
        return self.value
    
    def __repr__(self):
        return self.value
    
    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            for member in cls:
                if member.value == value.lower():
                    return member
        return None


class SCRAPPER(Enum):
    PLAYWRIGHT = 'playwright'
    SELENIUM = 'selenium'
    
    def __str__(self):
        return self.value
    