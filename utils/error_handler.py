# ==========================================
# Common Error Messages
# ==========================================

ERRORS = {
    "EMPTY_INPUT":
        "⚠ Please enter a message before sending.",

    "UNKNOWN_TASK":
        "⚠ I couldn't find the requested task.",

    "DATABASE":
        "⚠ A database error occurred. Please try again.",

    "MODEL":
        "⚠ The AI model returned an unexpected response.",

    "API":
        "⚠ Unable to contact the AI service at the moment.",

    "TIMEOUT":
        "⚠ The operation took too long and was cancelled.",

    "INVALID_ARGUMENT":
        "⚠ Invalid information was provided.",

    "UNSUPPORTED":
        "⚠ Sorry, I can't perform that request.",

    "DUPLICATE":
        "⚠ The same operation was detected multiple times.",

    "UNKNOWN":
        "⚠ An unexpected error occurred."
}


def get_error(error_key):

    return ERRORS.get(
        error_key,
        ERRORS["UNKNOWN"]
    )