# Convert text-based emotions into emojis.
# Code Example:
# Emoji Converter - Basic Version (No if, no loop)

msg = input("Enter your message: ")
msg = msg.replace(":)", "😊")
msg = msg.replace(":(", "☹️")
msg = msg.replace(":D", "😃")
msg = msg.replace(";)", "😉")
print(msg)

# Example Run:
# Enter your message: Hello :) I am learning Python from Saumya :D
# Output: Hello 😊 I am learning Python 😃

