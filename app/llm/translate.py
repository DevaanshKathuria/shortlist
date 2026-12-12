from app.parsing.errors import LLMUnavailableError, LLMConfigError


def status_to_error(status_code, message):
    # the raw status goes in the message, our label goes in the class
    text = f"{status_code} from provider: {message}"

    # temporary problems: waiting and retrying can fix these
    if status_code in (408, 429) or 500 <= status_code <= 599:
        return LLMUnavailableError(text)

    # permanent problems on our side: wrong key, no access, wrong model, bad request
    if status_code in (400, 401, 403, 404):
        return LLMConfigError(text)

    # a status we have not classified yet: fail loudly, never retry
    return LLMConfigError(f"unclassified status. {text}")