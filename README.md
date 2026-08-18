# goit-pycore-hw-06

Command Line Interface(CLI) Address Book bot using Python classes.

## Models (`models.py`)

- **`Field`**: Base class for storing values.
- **`Name`**: Contact name (cannot be empty).
- **`Phone`**: Phone number (must be 10 digits).
- **`Record`**: Stores a contact's name and a list of phones.
- **`AddressBook`**: Stores and manages all contact records.

## Extra Command: `add-phone`

Added a dedicated command to add a new phone number to an existing contact:
- **Syntax**: `add-phone [name] [phone]`
- **Handler**: `add_phone_to_contact` in `handlers.py`

Added method test_cases() to models.py with test cases.