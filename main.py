import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def categorize_transaction(merchant_description: str, amount: float) -> str:
    """Uses Claude to categorize a raw financial transaction."""
    prompt = (
        f"Categorize this transaction into one standard budget category "
        f"(Food, Transport, Utilities, Software, Entertainment, or Other). "
        f"Return only the category name.\n\n"
        f"Merchant: {merchant_description}\nAmount: ${amount:.2f}"
    )

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=50,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text.strip()

if __name__ == "__main__":
    sample = categorize_transaction("AMZN MKTP US*2K89L1", 42.50)
    print(f"Detected Category: {sample}")
