from config.limits import (
    MAX_AGENT_STEPS,
    MAX_TOOL_RETRIES,
    MAX_DUPLICATE_TOOL_CALLS,
)


class ExecutionGuard:

    def __init__(self):

        self.steps = 0

        self.retry_count = {}

        self.tool_calls = {}

    # ------------------------------------
    # Step Limit
    # ------------------------------------

    def allow_next_step(self):

        self.steps += 1

        return self.steps <= MAX_AGENT_STEPS

    # ------------------------------------
    # Retry Limit
    # ------------------------------------

    def allow_retry(self, tool_name):

        count = self.retry_count.get(tool_name, 0)

        if count >= MAX_TOOL_RETRIES:
            return False

        self.retry_count[tool_name] = count + 1

        return True

    # ------------------------------------
    # Duplicate Tool Detection
    # ------------------------------------

    def allow_tool_call(self, tool_name):

        count = self.tool_calls.get(tool_name, 0)

        if count >= MAX_DUPLICATE_TOOL_CALLS:
            return False

        self.tool_calls[tool_name] = count + 1

        return True

    # ------------------------------------
    # Reset Guard
    # ------------------------------------

    def reset(self):

        self.steps = 0

        self.retry_count = {}

        self.tool_calls = {}