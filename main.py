import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("API key not found")

    print("Hello from ai-agent!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    "Creating a client"

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    "Creating a chat completion object"
    messages = [
        {"role": "system", "content": system_prompt},
        {
            "role": "user",
            "content": args.user_prompt,
        },
    ]
    completion = client.chat.completions.create(
        model="openrouter/free", messages=messages, temperature=0
    )

    if completion.usage is not None:
        prompt_tokens = completion.usage.prompt_tokens
        completion_tokens = completion.usage.completion_tokens

    if args.verbose:
        print(
            f"Prompt tokens:{prompt_tokens}\nResponse tokens:{completion_tokens}\nUser prompt: {completion.choices[0].message.content}"
        )

    else:
        print(f"{completion.choices[0].message.content}")


if __name__ == "__main__":
    main()
