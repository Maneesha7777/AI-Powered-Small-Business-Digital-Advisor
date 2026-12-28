
from models.llm_config import get_llm
from prompts.business_analysis_prompt import business_analysis_prompt


# Get the Groq LLM
llm = get_llm()

# Connect prompt with LLM
business_analysis_chain = business_analysis_prompt | llm


# Sample business information
business_data = {
    "business_name": "Priya Boutique",
    "business_type": "Boutique",
    "employees": "3",
    "customer_management": "Customer details are maintained in notebooks",
    "marketing_method": "WhatsApp messages and occasional Instagram posts",
    "inventory_management": "Manually maintained in notebooks",
    "digital_tools": "WhatsApp and Excel",
    "main_challenge": "Difficulty managing customer orders and inventory"
}


# Generate business analysis
response = business_analysis_chain.invoke(business_data)

# Display the response
print("\n===== BUSINESS ANALYSIS =====\n")
print(response.content)
