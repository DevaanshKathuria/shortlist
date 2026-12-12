class ParserError(Exception):
    code = "unknown"

class ResumeError(ParserError):
    code = "unreadable_resume"

class ParseFailedError(ParserError):
    code = "parse_failed"

class LLMUnavailableError(ParserError):
    code = "llm_unavailable"

class LLMConfigError(ParserError):
    code = "llm_config_error"