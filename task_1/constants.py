from enum import Enum

class Command(Enum):
    HELLO = "hello"
    ADD = "add"
    ADD_PHONE = "add-phone" #new
    CHANGE = "change"
    PHONE = "phone"
    ALL = "all"
    CLOSE = "close"
    EXIT = "exit"