
from models.llm_config import get_llm

from prompts.roadmap_prompt import roadmap_prompt

from parsers.output_schemas import DigitalRoadmap


def generate_roadmap(business_data, analysis, recommendations):

    # Get the Groq LLM
    llm = get_llm()

    # Configure structured output
    structured_llm = llm.with_structured_output(
        DigitalRoadmap
    )

    # Create roadmap chain
    roadmap_chain = roadmap_prompt | structured_llm

    # Prepare roadmap input
    roadmap_input = {
        "business_name": business_data["business_name"],
        "business_type": business_data["business_type"],
        "employees": business_data["employees"],
        "digital_tools": business_data["digital_tools"],

        "business_analysis": analysis.model_dump_json(
            indent=2
        ),

        "digital_recommendations": recommendations.model_dump_json(
            indent=2
        )
    }

    # Generate roadmap
    roadmap = roadmap_chain.invoke(roadmap_input)

    return roadmap
