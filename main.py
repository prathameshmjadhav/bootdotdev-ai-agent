import argparse
import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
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

    for _ in range(20):
        completion = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
        if completion.usage is not None:
            prompt_tokens = completion.usage.prompt_tokens
            completion_tokens = completion.usage.completion_tokens

        message = completion.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                print(f"Calling function: {tool_call.function.name}({function_args})")
                result_message = call_function(tool_call, verbose=args.verbose)

                if not result_message["content"]:
                    raise Exception("Error: No content found")

                if args.verbose:
                    print(f"-> {result_message['content']}")

                messages.append(result_message)

            continue

        if args.verbose:
            print(
                f"Prompt tokens:{prompt_tokens}\nResponse tokens:{completion_tokens}\nUser prompt: {completion.choices[0].message.content}"
            )
            break

        else:
            print(f"{completion.choices[0].message.content}")
            break

    else:
        print("Maximum recursions reached")
        sys.exit(1)


if __name__ == "__main__":
    main()
