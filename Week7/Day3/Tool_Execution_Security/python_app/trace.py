
EVENTS = []


def record_event(event_type, **details):
    event = {
        "event": event_type,
        **details
    }
    EVENTS.append(event)
    print("[TOOL EVENT]", event)


def get_events():
    return EVENTS.copy()


def clear_events():
    EVENTS.clear()
