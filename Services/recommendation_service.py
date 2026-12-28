
from models.llm_config import get_llm

from prompts.recommendation_prompt import recommendation_prompt

from parsers.output_schemas import RecommendationReport


def generate_recommendations(business_data, analysis):

    # Get the Groq LLM
    llm = get_llm()

    # Configure structured recommendation output
    structured_llm = llm.with_structured_output(
        RecommendationReport
    )

    # Create recommendation chain
    recommendation_chain = recommendation_prompt | structured_llm

    # Prepare recommendation input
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

    # Generate recommendations
    recommendations = recommendation_chain.invoke(
        recommendation_input
    )

    return recommendations
