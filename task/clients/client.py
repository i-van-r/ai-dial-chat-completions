from aidial_client import Dial, AsyncDial

from task.clients.base import BaseClient
from task.constants import DIAL_ENDPOINT
from task.models.message import Message
from task.models.role import Role

class DialClient(BaseClient):
    def __init__(self, deployment_name: str):
        super().__init__(deployment_name)
        # 1. Create Dial client
        self._client = Dial(
            base_url=DIAL_ENDPOINT,
            api_key=self._api_key
        )
        # 2. Create AsyncDial client
        self._async_client = AsyncDial(
            base_url=DIAL_ENDPOINT,
            api_key=self._api_key
        )

    def get_completion(self, messages: list[Message]) -> Message:
        response = self._client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=[msg.to_dict() for msg in messages]
        )
        choices = getattr(response, "choices", None)
        if not choices:
            raise Exception("No choices in response found")
        content = choices[0].message.content
        print(content)
        return Message(role=Role.ASSISTANT, content=content)

    async def stream_completion(self, messages: list[Message]) -> Message:
        contents = []
        stream = await self._async_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=[msg.to_dict() for msg in messages],
            stream=True
        )
        async for chunk in stream:
            delta = getattr(chunk.choices[0], "delta", None)
            if delta and hasattr(delta, "content") and delta.content is not None:
                content_chunk = delta.content
                print(content_chunk, end='', flush=True)
                contents.append(content_chunk)
        print()  # End of streaming
        full_content = ''.join(contents)
        return Message(role=Role.ASSISTANT, content=full_content)