
from services.business_service import analyze_business
from services.recommendation_service import generate_recommendations


# ==========================================
# STEP 1: SAMPLE BUSINESS INFORMATION
# ==========================================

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


# ==========================================
# STEP 2: BUSINESS ANALYSIS
# ==========================================

print("\n===== BUSINESS ANALYSIS =====\n")

analysis = analyze_business(business_data)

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
# STEP 3: DIGITAL RECOMMENDATIONS
# ==========================================

print("\n===== DIGITAL RECOMMENDATIONS =====\n")

recommendations = generate_recommendations(
    business_data,
    analysis
)


for item in recommendations.recommendations:

    print("\nRecommendation:", item.recommendation_title)

    print("\nProblem Addressed:")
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
# STEP 4: EXPECTED BENEFITS
# ==========================================

print("\n===== EXPECTED BENEFITS =====\n")

for benefit in recommendations.expected_benefits:
    print("-", benefit)


print("\n===== TEST COMPLETED SUCCESSFULLY =====")
