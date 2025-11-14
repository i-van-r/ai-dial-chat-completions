import argparse
import asyncio

from task.clients.client import DialClient
from task.constants import DIALX_DEPLOYMENT
from task.models.message import Message
from task.models.role import Role


async def start(stream: bool) -> None:

    client = DialClient(deployment_name=DIALX_DEPLOYMENT)
    history = [Message(role=Role.SYSTEM, content="You are a helpful assistant")]
    print("Provide System prompt or press 'enter' to continue.")
    while True:
        user_input = input("> ")
        if user_input.lower() == "exit":
            print("Exiting the chat. Goodbye!")
            break
        history.append(Message(role=Role.USER, content=user_input))
        # Choose streaming or regular
        if stream:
            response = await client.stream_completion(history)
        else:
            response = client.get_completion(history)
        print(f"AI: {response.content}")
        history.append(response)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run DIAL chat app.")
    parser.add_argument(
        "--stream",
        action="store_true",
        help="Enable streaming mode for completions."
    )
    args = parser.parse_args()
    print(f"{args.stream}")
    asyncio.run(start(stream=args.stream))