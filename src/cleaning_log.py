class CleaningLog:
    def __init__(self):
        self.entries = []

    def add(self, step, detail, reason):
        self.entries.append(
            {"step": step, "detail": detail, "reason": reason}
        )