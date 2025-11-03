import reflex as rx


class CounterState(rx.State):
    """The state for the counter app."""

    count: int = 0

    @rx.event
    def increment(self):
        """Increment the count."""
        self.count += 1

    @rx.event
    def decrement(self):
        """Decrement the count."""
        self.count -= 1

    @rx.event
    def reset_count(self):
        """Reset the count to zero."""
        self.count = 0