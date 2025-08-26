from playwright.sync_api import sync_playwright

class GmailAgent:
    def create_steps(self, email_data):
        steps = [
            {"action": "navigate", "url": "https://mail.google.com"},
            {"action": "click", "selector": "div.T-I.T-I-KE.L3"},                # Gmail Compose button
            {"action": "fill", "selector": "textarea[name=to]", "value": email_data["recipient"]},
            {"action": "fill", "selector": "input[name=subjectbox]", "value": email_data["subject"]},
            {"action": "fill", "selector": "div[aria-label='Message Body']", "value": email_data["body"]},
            {"action": "click", "selector": "div[aria-label*='Send']"},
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
