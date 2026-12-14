from pydantic import BaseModel, Field

class VisualAttributes(BaseModel):
    
    product_type: str = Field(
        caption = "Type of product shown in the image"
    )
    
    colours: list[str] = Field(
        caption = "Main body colour of the product shown in the image do not include rgb lighting"
    )

    brand: str | None = Field(
        caption = "Brand name of the product if it is visible in the image do not assume anything otherwise let it be None"
    )
    
    visible_features: list[str] = Field(
        caption = "Any features of the product visible from the image other than its body colour and brand name, here also do not assume anything only include what is there in the image"
    )
    
    caption: str = Field(
        caption = "One short factual description based only on the image"
    )