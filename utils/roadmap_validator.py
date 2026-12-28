
import re


# ==========================================
# 1. BASIC ROADMAP VALIDATION
# ==========================================

def validate_roadmap(roadmap):

    warnings = []

    roadmap_text = roadmap.model_dump_json().lower()

    # Check number of phases

    if len(roadmap.phases) != 3:

        warnings.append(
            "The roadmap must contain exactly three phases."
        )

    # Check invented schedules and durations

    schedule_patterns = [
        r"\bdaily\b",
        r"\bweekly\b",
        r"\bmonthly\b",
        r"\bquarterly\b",
        r"\bevery day\b",
        r"\bevery week\b",
        r"\bevery month\b",
        r"\bevery quarter\b",
        r"\b\d+\s*(minutes?|hours?|days?|weeks?|months?|quarters?)\b"
    ]

    if any(
        re.search(pattern, roadmap_text)
        for pattern in schedule_patterns
    ):

        warnings.append(
            "Review schedules and durations. "
            "Check whether they were actually provided by the business."
        )

    # Check unsupported automation claims

    automation_patterns = [
        r"real[- ]time",
        r"automatically deduct",
        r"automatic.*inventory update",
        r"automatically.*sync",
        r"automatically.*update.*inventory"
    ]

    if any(
        re.search(pattern, roadmap_text)
        for pattern in automation_patterns
    ):

        warnings.append(
            "Review inventory or automation claims. "
            "Confirm that the required data entry and configuration exist."
        )

    # Check backup claims

    backup_patterns = [
        r"basic cloud backup",
        r"automatic cloud backup",
        r"automatically backed up",
        r"guaranteed backup"
    ]

    if any(
        re.search(pattern, roadmap_text)
        for pattern in backup_patterns
    ):

        warnings.append(
            "Review backup claims. Cloud storage or synchronization "
            "does not automatically guarantee a reliable backup."
        )

    # Check software pricing claims

    pricing_patterns = [
        r"free plan",
        r"free tier",
        r"available for free"
    ]

    if any(
        re.search(pattern, roadmap_text)
        for pattern in pricing_patterns
    ):

        warnings.append(
            "Verify software pricing and free-plan availability."
        )

    # Check guaranteed business outcomes

    outcome_patterns = [
        r"guaranteed sales",
        r"guaranteed growth",
        r"eliminate all errors",
        r"perfect inventory accuracy"
    ]

    if any(
        re.search(pattern, roadmap_text)
        for pattern in outcome_patterns
    ):

        warnings.append(
            "Review claims that promise guaranteed business results."
        )

    return warnings


# ==========================================
# 2. RECOMMENDATION TRACEABILITY
# ==========================================

def validate_roadmap_recommendations(
    roadmap,
    recommendations
):

    warnings = []

    # Collect original recommendation titles

    approved_titles = {
        recommendation.recommendation_title.strip().casefold()
        for recommendation in recommendations.recommendations
    }

    # Check every roadmap task

    for phase in roadmap.phases:

        for task in phase.tasks:

            source_title = (
                task.source_recommendation.strip().casefold()
            )

            if not source_title:

                warnings.append(
                    f"Task '{task.task_description}' "
                    "does not identify a source recommendation."
                )

            elif source_title not in approved_titles:

                warnings.append(
                    f"Task '{task.task_description}' refers to "
                    f"'{task.source_recommendation}', which does not "
                    "exist in the original recommendation report."
                )

    return warnings


# ==========================================
# 3. TASK STATUS VALIDATION
# ==========================================

def validate_task_statuses(roadmap):

    warnings = []

    for phase in roadmap.phases:

        for task in phase.tasks:

            status = task.implementation_status

            verification = task.verification_required

            note = task.verification_note.strip().casefold()

            task_name = task.task_description

            # Ready to implement must not require verification

            if (
                status == "Ready to implement"
                and verification
            ):

                warnings.append(
                    f"Task '{task_name}' is marked Ready to implement "
                    "but verification is required."
                )

            # Requires verification must have verification enabled

            if (
                status == "Requires verification"
                and not verification
            ):

                warnings.append(
                    f"Task '{task_name}' is marked Requires verification "
                    "but verification_required is False."
                )

            # Verification must have a proper explanation

            if (
                verification
                and note in ["", "not required"]
            ):

                warnings.append(
                    f"Task '{task_name}' requires verification "
                    "but has no proper verification note."
                )

            # Configuration must explain the required setup

            if (
                status == "Requires configuration"
                and note in ["", "not required"]
            ):

                warnings.append(
                    f"Task '{task_name}' requires configuration "
                    "but does not explain the required setup."
                )

    return warnings

