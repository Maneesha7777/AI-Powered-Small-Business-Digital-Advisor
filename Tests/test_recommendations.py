
from models.llm_config import get_llm

from prompts.business_analysis_prompt import business_analysis_prompt
from prompts.recommendation_prompt import recommendation_prompt

from parsers.output_schemas import (
    BusinessAnalysis,
    RecommendationReport
)


# Get the Groq LLM
llm = get_llm()


# ==========================================
# STEP 1: BUSINESS ANALYSIS
# ==========================================

# Configure structured output
structured_llm = llm.with_structured_output(BusinessAnalysis)

# Create business analysis chain
analysis_chain = business_analysis_prompt | structured_llm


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
print("\n===== BUSINESS ANALYSIS =====\n")

analysis = analysis_chain.invoke(business_data)

print("Business Summary:")
print(analysis.business_summary)

print("\nDigital Maturity Level:")
print(analysis.digital_maturity_level)

print("\nIdentified Problems:")
for problem in analysis.identified_problems:
    print("-", problem)

print("\nImprovement Areas:")
for area in analysis.improvement_areas:
    print("-", area)


# ==========================================
# STEP 2: DIGITAL RECOMMENDATIONS
# ==========================================

# Configure structured recommendation output
structured_recommendation_llm = llm.with_structured_output(
    RecommendationReport
)

# Create recommendation chain
recommendation_chain = recommendation_prompt | structured_recommendation_llm


# Prepare recommendation input using analysis results
recommendation_input = {
    "business_name": business_data["business_name"],
    "business_type": business_data["business_type"],
    "employees": business_data["employees"],

    "identified_problems": "\n".join(
        f"- {item}" for item in analysis.identified_problems
    ),

    "improvement_areas": "\n".join(
        f"- {item}" for item in analysis.improvement_areas
    ),

    "digital_tools": business_data["digital_tools"]
}


# Generate structured recommendations
recommendations = recommendation_chain.invoke(recommendation_input)


# ==========================================
# STEP 3: DISPLAY RECOMMENDATIONS
# ==========================================

print("\n===== DIGITAL TRANSFORMATION RECOMMENDATIONS =====\n")

for item in recommendations.recommendations:

    print("\nRecommendation:", item.recommendation_title)

    print("Problem Addressed:")
    print(item.problem_addressed)

    print("\nSuggested Solution:")
    print(item.suggested_solution)

    print("\nReason:")
    print(item.reason)

    print("\nImplementation Steps:")
    for step in item.implementation_steps:
        print("-", step)

    print("\n" + "-" * 50)


# ==========================================
# STEP 4: DISPLAY EXPECTED BENEFITS
# ==========================================

print("\n===== EXPECTED BENEFITS =====\n")

for benefit in recommendations.expected_benefits:
    print("-", benefit)
