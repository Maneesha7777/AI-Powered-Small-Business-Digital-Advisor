
from models.llm_config import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain digital transformation in small businesses in simple words."
)

print(response.content)