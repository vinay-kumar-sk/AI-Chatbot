from database import save_message, load_messages

save_message(
    "vinay",
    "user",
    "Hello",
    "10:30 AM"
)

save_message(
    "vinay",
    "assistant",
    "Hi Vinay!",
    "10:31 AM"
)

messages = load_messages("vinay")

for msg in messages:
    print(msg)