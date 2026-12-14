import asyncio

from src.agents.vision_agent import VisionAgent

async def main():
    agent = VisionAgent()

    try:
        result = await agent.extract_attributes(
            "tests/images/oneplus.jpg"
        )

        print(result.model_dump_json(indent=2))

    except FileNotFoundError as error:
        print("Error:", error)

asyncio.run(main())