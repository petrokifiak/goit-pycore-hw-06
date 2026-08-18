from config import ERRORS

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            # Check if the ValueError is our specific "Invalid command" error
            if str(e) == ERRORS["invalid_command"]:
                return ERRORS["invalid_command"]
            return ERRORS["missing_args"]
        except KeyError:
            return ERRORS["contact_not_found"]
        except IndexError:
            return ERRORS["missing_args"]

    return inner
