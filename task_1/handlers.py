from decorators import input_error
from constants import Command
from config import ERRORS, MESSAGES
from models import AddressBook, Record

@input_error
def add_contact(args: list[str], book: AddressBook) -> str:
    name, phone = args
    record = book.find(name)
    if record is None:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
    else:
        record.add_phone(phone)
    return MESSAGES["contact_added"]

@input_error
def change_contact(args: list[str], book: AddressBook) -> str:
    if len(args) == 3:
        name, old_phone, new_phone = args
    elif len(args) == 2:
        name, new_phone = args
        record = book.find(name)
        if not record:
            raise KeyError
        if record.phones:
            old_phone = record.phones[0].value
        else:
            record.add_phone(new_phone)
            return MESSAGES["contact_updated"]
    else:
        raise IndexError

    record = book.find(name)
    if not record:
        raise KeyError
    record.edit_phone(old_phone, new_phone)
    return MESSAGES["contact_updated"]

@input_error    
def add_phone_to_contact(args: list[str], book: AddressBook) -> str:
    name, phone = args
    record = book.find(name)
    if record is None:
        raise KeyError
    record.add_phone(phone)
    return MESSAGES["phone_added"]

@input_error
def show_phone(args: list[str], book: AddressBook) -> str:
    name = args[0]
    record = book.find(name)
    if not record:
        raise KeyError
    return "; ".join(p.value for p in record.phones)

@input_error
def show_all(adderss_book: AddressBook) -> str:
    if not adderss_book.data:
        return MESSAGES["no_contacts"]
    return "\n".join(str(record) for record in adderss_book.data.values())

@input_error
def execute_command(command: str, args: list[str], adderss_book: AddressBook) -> str:
    if command == Command.HELLO.value:
        return MESSAGES["hello"]
    elif command == Command.ADD.value:
        return add_contact(args, adderss_book)
    elif command == Command.CHANGE.value:
        return change_contact(args, adderss_book)
    elif command == Command.PHONE.value:
        return show_phone(args, adderss_book)
    elif command == Command.ADD_PHONE.value:
        return add_phone_to_contact(args, adderss_book)
    elif command == Command.ALL.value:
        return show_all(adderss_book)
    else:
        raise ValueError(ERRORS["invalid_command"])