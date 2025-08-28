# Cross Platform Action Agent

## Overview

This project is a prototype automation system that can perform user tasks like sending emails across multiple web services (Gmail and Outlook). It accepts natural language instructions, interprets them using a mocked parser, and controls web browsers to complete the action via Playwright automation.

## Features

- Parse natural language instructions (e.g., “Send an email to janhvi@gmail.com saying 'Hello'”)
- Automated browser control with Playwright for Gmail and Outlook web interfaces
- Modular provider abstraction for easy extension to other services
- Basic logging of parsed instructions and steps
- Error handling during execution

## Requirements

- Python 3.10 or newer
- Playwright package

## Setup

1. Create & activate a virtual environment:
```
py -3.10 -m venv venv
.\venv\Scripts\activate
```

2. Install dependencies:
```
pip install -r requirements.txt
```

3. Install Playwright browsers:
```
playwright install
```

## Usage

Run the agent for a specific provider:
```
python agent.py --provider gmail "send an email to janhvi@gmail.com saying 'Hello from automation!'"
```

Or for Outlook:
```
python agent.py --provider outlook "send an email to janhvi@gmail.com saying 'Hello from automation!'"
```

## Extending

- Add more providers by creating modules with specific browser automation logic.
- Improve the natural language parser to handle more complex instructions.
- Integrate real authentication flows for fully automated login.
- While the agent demonstrates browser-based automation for composing and filling Gmail’s UI elements, direct automated login is blocked by Google for security. For a real deployment, OAuth/API approaches and secure session management would be used.