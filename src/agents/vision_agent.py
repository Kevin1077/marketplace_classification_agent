from pathlib import Path
import httpx
from src.models.vision import VisualAttributes
import base64

class VisionAgent():
    
    def __init__(self):
        self.model = "qwen2.5vl:3b"
        self.num_ctx = 8192
        self.base_url = "http://localhost:11434/api/chat"

    async def extract_attributes(self, image_path: str) -> VisualAttributes:
        image = Path(image_path)
        if not image.is_file():
            raise FileNotFoundError(
                f"Product image not found: {image_path}"
            )
        image_bytes = image.read_bytes()
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        payload = {
            "model" : self.model,
            "stream" : False,
            "format" : VisualAttributes.model_json_schema(),
            "options" : {
                "num_ctx" : self.num_ctx,
                "num_predict" : 300,
                "temperature" : 0
            },
            "messages" : [
                {
                    "role" : "user",
                    "content" : (
                        "Analyze this product image and extract visual attributes. "
                        "Follow these rules carefully: "
                        "1. product_type: Identify the type of product shown. "
                        "2. colours: List the main body colours, not LED colours. "
                        "3. brand: Read the exact brand name printed on the product. "
                        "Return null if the text is unreadable. "
                        "4. visible_features: List observable physical features such as "
                        "buttons, cables, lighting, shape, and texture. "
                        "Do not include the brand or body colour in this list. "
                        "5. caption: Write one short factual sentence describing the product. "
                        "Do not guess specifications that cannot be observed."
                    ),
                    "images" : [image_base64]
                }
            ]
        }

        timeout = httpx.Timeout(
            connect=10.0,
            read=600.0,
            write=60.0,
            pool=10.0
        )

        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                response = await client.post(self.base_url, json=payload)
                response.raise_for_status()
                result = response.json()
        
        except httpx.TimeoutException as error:
            raise RuntimeError(
                "Vision model request timeout"
            ) from error

        except httpx.HTTPStatusError as error:
            raise RuntimeError(
                f"Ollama returned: {error.response.status_code}"
            )from error

        except httpx.RequestError as error:
            raise RuntimeError(
                f"Unable to communicate with ollama: {error}"
            )from error
        
        visual_result = VisualAttributes.model_validate_json(
            result["message"]["content"]
        )

        return visual_result



