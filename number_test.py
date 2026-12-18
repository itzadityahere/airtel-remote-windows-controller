import keyboard

print("AIRTEL REMOTE - NUMBER TEST")
print("Press number buttons. Press ESC to exit.\n")

keyboard.hook(
    lambda event: print(
        f"{event.event_type:5} | KEY: {event.name}"
    )
)

keyboard.wait("esc")
