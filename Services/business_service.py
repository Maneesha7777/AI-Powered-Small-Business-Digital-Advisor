from models.llm_config import get_llm

from prompts.business_analysis_prompt import business_analysis_prompt

from parsers.output_schemas import BusinessAnalysis


def analyze_business(business_data):

    # Get the Groq LLM
    llm = get_llm()

    # Configure structured output
    structured_llm = llm.with_structured_output(
        BusinessAnalysis
    )

    # Create business analysis chain
    analysis_chain = business_analysis_prompt | structured_llm

    # Generate business analysis
    analysis = analysis_chain.invoke(business_data)

    return analysis