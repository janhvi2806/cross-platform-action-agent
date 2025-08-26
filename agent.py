import argparse
import logging
from llm_parser import parse_instruction
from providers.gmail import GmailAgent
from providers.outlook import OutlookAgent

logging.basicConfig(level=logging.INFO, filename="agent.log", filemode="w", format="%(asctime)s %(levelname)s:%(message)s")

def main():
    parser = argparse.ArgumentParser(description="Cross-platform UI Action Agent")
    parser.add_argument("instruction", type=str, help="Natural language command")
    parser.add_argument("--provider", choices=["gmail", "outlook"], required=True, help="Target email provider")

    args = parser.parse_args()
    email_data = parse_instruction(args.instruction)

    logging.info(f"Parsed Instruction: {email_data}")

    if args.provider == "gmail":
        agent = GmailAgent()
    elif args.provider == "outlook":
        agent = OutlookAgent()
    else:
        print("Provider not supported.")
        return

    steps = agent.create_steps(email_data)
    logging.info(f"Execution steps: {steps}")

    try:
        agent.execute(steps)
        logging.info("Action completed successfully")
    except Exception as e:
        logging.error(f"Failed to perform action: {e}")

if __name__ == "__main__":
    main()
