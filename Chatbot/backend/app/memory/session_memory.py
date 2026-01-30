

from typing import List, Dict


class SessionMemory:
    """
    Short-term conversational memory.
    Memory is limited to the current session only
    and should be cleared when the session ends.
    """

    def __init__(self, max_turns: int = 5):
        self.max_turns = max_turns
        self.messages: List[Dict[str, str]] = []

    def add_user_message(self, content: str):
        self.messages.append({
            "role": "user",
            "content": content
        })
        self._trim_memory()

    def add_assistant_message(self, content: str):
        self.messages.append({
            "role": "assistant",
            "content": content
        })
        self._trim_memory()

    def get_memory(self) -> List[Dict[str, str]]:
        """
        Return conversation memory in chat format.
        """
        return self.messages

    def clear(self):
        """
        Clear session memory.
        """
        self.messages = []

    def _trim_memory(self):
        """
        Keep only the last N conversation turns.
        """
        if len(self.messages) > self.max_turns * 2:
            self.messages = self.messages[-self.max_turns * 2:]