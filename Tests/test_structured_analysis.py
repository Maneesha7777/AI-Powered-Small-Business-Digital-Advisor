
from models.llm_config import get_llm
from prompts.business_analysis_prompt import business_analysis_prompt
from parsers.output_schemas import BusinessAnalysis


# Get Groq LLM
llm = get_llm()

# Configure structured output
structured_llm = llm.with_structured_output(BusinessAnalysis)

# Connect prompt with structured LLM
business_analysis_chain = business_analysis_prompt | structured_llm


# Sample boutique information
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


# Generate structured analysis
response = business_analysis_chain.invoke(business_data)


# Display the structured result
print("\n===== STRUCTURED BUSINESS ANALYSIS =====\n")

print("Business Summary:")
print(response.business_summary)

print("\nDigital Maturity Level:")
print(response.digital_maturity_level)

print("\nIdentified Problems:")
for problem in response.identified_problems:
    print("-", problem)

print("\nImprovement Areas:")
for area in response.improvement_areas:
    print("-", area)

print("\nRecommended Actions:")
for action in response.recommended_actions:
    print("-", action)


# Display the complete Pydantic object
print("\n===== COMPLETE STRUCTURED OBJECT =====\n")
print(response.model_dump())
