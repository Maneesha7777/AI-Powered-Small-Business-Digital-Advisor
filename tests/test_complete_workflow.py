
from services.roadmap_service import generate_roadmap

from parsers.output_schemas import (
    BusinessAnalysis,
    Recommendation,
    RecommendationReport
)

from utils.roadmap_validator import (
    validate_roadmap,
    validate_roadmap_recommendations,
    validate_task_statuses
)


# ==========================================
# STEP 1: BUSINESS INFORMATION
# ==========================================

business_data = {

    "business_name": "Priya Boutique",

    "business_type": "Boutique",

    "employees": "3",

    "digital_tools": "WhatsApp and Excel"
}


# ==========================================
# STEP 2: SAMPLE BUSINESS ANALYSIS
# ==========================================

analysis = BusinessAnalysis(

    business_summary=(
        "Priya Boutique is a small boutique with 3 employees. "
        "Customer details and inventory are maintained manually "
        "using notebooks. WhatsApp and Excel are the existing "
        "digital tools."
    ),

    digital_maturity_level="Beginner",

    identified_problems=[
        "Customer information is stored on paper.",
        "Inventory tracking is manual and prone to errors.",
        "There is no centralized order tracking system.",
        "Marketing activities are irregular.",
        "Sales and inventory reporting is limited."
    ],

    improvement_areas=[
        "Digital customer database.",
        "Structured inventory tracking.",
        "Digital order management.",
        "Organized social media marketing.",
        "Basic sales and inventory reporting."
    ],

    recommended_actions=[
        "Create a structured customer database.",
        "Maintain a digital inventory transaction log.",
        "Introduce a digital order tracking system."
    ]
)


# ==========================================
# STEP 3: SAMPLE DIGITAL RECOMMENDATIONS
# ==========================================

recommendations = RecommendationReport(

    recommendations=[

        Recommendation(

            recommendation_title="Digital Customer Database",

            problem_addressed=(
                "Customer information is stored in physical notebooks."
            ),

            suggested_solution=(
                "Maintain customer details in an Excel spreadsheet."
            ),

            reason=(
                "A spreadsheet makes customer information "
                "easier to search and organize."
            ),

            implementation_steps=[
                "Create a customer database worksheet.",
                "Add customer name and contact details.",
                "Enter existing customer records."
            ],

            implementation_status="Ready to implement",

            verification_required=False,

            verification_note="Not required"
        ),

        Recommendation(

            recommendation_title="Structured Inventory Tracking",

            problem_addressed=(
                "Inventory is maintained manually."
            ),

            suggested_solution=(
                "Create an inventory sheet and a separate "
                "stock transaction log."
            ),

            reason=(
                "Recorded stock transactions can be used "
                "to calculate current inventory balances."
            ),

            implementation_steps=[
                "Create an inventory worksheet.",
                "Create a stock transaction worksheet.",
                "Record incoming and outgoing stock.",
                "Configure formulas to calculate stock balances."
            ],

            implementation_status="Requires configuration",

            verification_required=False,

            verification_note=(
                "Configure the transaction table and stock "
                "calculation formulas."
            )
        ),

        Recommendation(

            recommendation_title="Digital Order Tracking",

            problem_addressed=(
                "Customer orders are difficult to track."
            ),

            suggested_solution=(
                "Maintain an order tracking spreadsheet."
            ),

            reason=(
                "It provides a central record of customer orders "
                "and their current status."
            ),

            implementation_steps=[
                "Create an Orders worksheet.",
                "Add order details and customer information.",
                "Record each new order.",
                "Record the corresponding stock-out transaction."
            ],

            implementation_status="Requires configuration",

            verification_required=False,

            verification_note=(
                "Configure order fields and establish "
                "a consistent stock transaction process."
            )
        )
    ],

    expected_benefits=[
        "Easier access to customer information.",
        "Better visibility into order status.",
        "Improved inventory record keeping."
    ]
)


# ==========================================
# STEP 4: GENERATE DIGITAL ROADMAP
# ==========================================

print("\n===== DIGITAL TRANSFORMATION ROADMAP =====\n")

roadmap = generate_roadmap(
    business_data,
    analysis,
    recommendations
)


# ==========================================
# STEP 5: ROADMAP VALIDATION
# ==========================================

print("\n===== ROADMAP VALIDATION =====\n")


# Validation 1: Basic roadmap checks

basic_warnings = validate_roadmap(roadmap)


# Validation 2: Recommendation traceability

recommendation_warnings = validate_roadmap_recommendations(
    roadmap,
    recommendations
)


# Validation 3: Task implementation status checks

status_warnings = validate_task_statuses(roadmap)


# Combine all validation warnings

all_warnings = (
    basic_warnings
    + recommendation_warnings
    + status_warnings
)


# Display validation results

if all_warnings:

    print("Warnings found:\n")

    for warning in all_warnings:

        print("-", warning)

else:

    print("No predefined validation warnings found.")


print("\nTotal warnings:", len(all_warnings))


# ==========================================
# STEP 6: DISPLAY ROADMAP SUMMARY
# ==========================================

print("\n===== ROADMAP SUMMARY =====\n")

print(roadmap.roadmap_summary)


# ==========================================
# STEP 7: DISPLAY ROADMAP PHASES
# ==========================================

for phase in roadmap.phases:

    print("\nPhase:", phase.phase_name)

    # Display objectives

    print("\nObjectives:")

    for objective in phase.objectives:

        print("-", objective)


    # Display roadmap tasks

    print("\nTasks:")

    for index, task in enumerate(phase.tasks, start=1):

        print(f"\nTask {index}:")

        print(
            "Description:",
            task.task_description
        )

        print(
            "Source Recommendation:",
            task.source_recommendation
        )

        print(
            "Implementation Status:",
            task.implementation_status
        )

        print(
            "Verification Required:",
            task.verification_required
        )

        print(
            "Verification Note:",
            task.verification_note
        )


    # Display expected outcomes

    print("\nExpected Outcomes:")

    for outcome in phase.expected_outcomes:

        print("-", outcome)


    print("\n" + "-" * 55)


# ==========================================
# STEP 8: TEST COMPLETION
# ==========================================

print("\n===== ROADMAP TEST COMPLETED =====")
