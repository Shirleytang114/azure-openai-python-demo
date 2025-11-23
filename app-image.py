from openai import OpenAI
from configparser import ConfigParser
from IPython.display import Image, display
import base64

# Load configuration from config.ini
config = ConfigParser()
config.read("config.ini")

client = OpenAI(
    api_key=config.get("AzureOpenAI", "API_KEY"),
    base_url=config.get("AzureOpenAI", "END_POINT"),
    default_query={"api-version": "preview"},
)

def image_local_global(image_url):
    if "http" in image_url:
        return image_url
    else:
        with open(image_url, "rb") as image_file:
            image_data = base64.b64encode(image_file.read()).decode("utf-8")
        return f"data:image/jpeg;base64,{image_data}"

# question="圖片中的生物是什麼？"
# question="請問牠在幹嘛？"

question = """
我的公司剛剛聘請了這兩隻動物來上班。
請分別給他們職稱以及工作項目。
"""
image_url = "https://imgcdn.cna.com.tw/www/WebPhotos/800/20240225/2000x1333_wmkn_56954059532653_0.jpg"
image_url_2 = "dog.jpg"

response = client.responses.create(
    model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT4o_Mini"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT5_Nano"),
    max_output_tokens=1000,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": question},
                {"type": "input_image", "image_url": image_local_global(image_url)},
                {"type": "input_image", "image_url": image_local_global(image_url_2)},
            ],
        }
    ],
)

# print(response.model_dump_json(indent=2))
print(f"Q: {question}")
print(f"A: {response.output_text}")
# Display the image
display(Image(url=image_url))
display(Image(url=image_url_2))