import re

def parse_instruction(command):
    """
    Simple parser extracting recipient, subject, body.
    Example: "Send an email to Alice about the meeting at 2pm"
    """
    recipient = re.search(r'to (\S+@\S+|\w+)', command)
    subject = re.search(r'about (.+?)(?: saying|$)', command)
    body = re.search(r'saying [\'"]?(.+)[\'"]?', command)

    return {
        "recipient": recipient.group(1) if recipient else "unknown",
        "subject": subject.group(1) if subject else "No subject",
        "body": body.group(1) if body else "",
    }
