from playwright.sync_api import sync_playwright

class OutlookAgent:
    def create_steps(self, email_data):
        steps = [
            {"action": "navigate", "url": "https://outlook.office.com/mail/"},
            {"action": "click", "selector": "button[title='New message']"},
            {"action": "fill", "selector": "input[aria-label='To']", "value": email_data["recipient"]},
            {"action": "fill", "selector": "input[aria-label='Add a subject']", "value": email_data["subject"]},
            {"action": "fill", "selector": "div[aria-label='Message body']", "value": email_data["body"]},
            {"action": "click", "selector": "button[title='Send']"},
        ]
        return steps

    def execute(self, steps):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            for step in steps:
                if step["action"] == "navigate":
                    page.goto(step["url"])
                    page.wait_for_timeout(3000)
                elif step["action"] == "click":
                    page.click(step["selector"])
                elif step["action"] == "fill":
                    page.fill(step["selector"], step["value"])
            browser.close()
