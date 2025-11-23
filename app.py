from openai import OpenAI
from configparser import ConfigParser

# Load configuration from config.ini
config = ConfigParser()
config.read("config.ini")

client = OpenAI(
    api_key=config.get("AzureOpenAI", "API_KEY"),
    base_url=config.get("AzureOpenAI", "END_POINT"),
    default_query={"api-version": "preview"},
)

question = """
請推薦給我三個台北的景點。
"""

response = client.responses.create(
    model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT4o_Mini"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT41_Nano"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT5_Nano"),
    input=question,
    # max_output_tokens=1000,
    # reasoning={"effort": "minimal"}, #GPT5-only
)

print(response.model_dump_json(indent=2))
print(f"Q: {question}")
# print(f"A: {response.output[0].content[0].text}")
# print(f"A:{response.output[1].content[0].text}")
print(f"A: {response.output_text}")

second_question = """
請告訴我，這些地點附近分別有什麼好吃的？
"""
second_response = client.responses.create(
    model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT4o_Mini"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT41_Nano"),
    # model=config.get("AzureOpenAI", "DEPLOYMENT_NAME_GPT5_Nano"),
    previous_response_id=response.id,
    input=[{"role": "user", "content": second_question}],
)

# print(second_response.model_dump_json(indent=2))
print(f"Q: {second_question}")
# print(f"A: {second_response.output[0].content[0].text}")
# print(f"A: {second_response.output[1].content[0].text}")
print(f"A: {second_response.output_text}")