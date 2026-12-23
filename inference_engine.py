"""
C++ Programming Error Advisor inference engine (Python implementation).

Provides deterministic rule evaluation, symptom-match scoring, conflict
detection, candidate ruling-out, partial-match ranking, and backward-chaining
follow-up question selection over knowledge_base.py.
"""

from knowledge_base import (
    DIAGNOSTIC_RULES,
    ISSUE_DESCRIPTIONS,
    OPPOSITE_PAIRS,
    SYMPTOM_DESCRIPTIONS,
    conflicting_observation,
    diagnosis_action,
)


class InferenceEngine:
    """Rule-based diagnostic inference engine operating over knowledge_base.py."""

    def __init__(self):
        self.observed_symptoms: list[str] = []
        self.denied_symptoms: list[str] = []

    # -------------------------------------------------
    # 1. Knowledge base rule & symptom inspection
    # -------------------------------------------------

    def inspect_rule_symptoms(self, issue: str) -> list[str]:
        """Extract the list of symptoms required by a diagnosis rule."""
        if issue not in DIAGNOSTIC_RULES:
            raise KeyError(f"Unknown diagnosis issue: {issue}")
        return list(DIAGNOSTIC_RULES[issue])

    @staticmethod
    def compare_symptoms(
        required: list[str],
        observed: list[str],
    ) -> tuple[list[str], list[str]]:
        """Compare required rule symptoms against currently observed symptoms."""
        observed_set = set(observed)
        matched = [s for s in required if s in observed_set]
        missing = [s for s in required if s not in observed_set]
        return matched, missing

    def score_em(
        self,
        issue: str,
        observed: list[str] | None = None,
    ) -> tuple[list[str], list[str], int]:
        """Calculate how well a diagnosis matches the observed symptoms."""
        if observed is None:
            observed = self.observed_symptoms

        required = self.inspect_rule_symptoms(issue)
        matched, missing = self.compare_symptoms(required, observed)

        total = len(required)
        if total == 0:
            return matched, missing, 0

        matched_count = len(matched)
        percent = int(round(matched_count / total * 100))
        return matched, missing, percent

    def has_conflicting_observation(self, symptom: str) -> bool:
        """Check whether an opposite of `symptom` has already been observed."""
        return conflicting_observation(symptom, self.observed_symptoms)

    def ruled_out(self, issue: str) -> bool:
        """
        Return True if a diagnosis requires a symptom that the user denied
        or one whose opposite was already observed.
        """
        required = self.inspect_rule_symptoms(issue)
        denied_set = set(self.denied_symptoms)
        for symptom in required:
            if symptom in denied_set or self.has_conflicting_observation(symptom):
                return True
        return False

    # -------------------------------------------------
    # 2. Ranking, confirmation & partial matching
    # -------------------------------------------------

    def ranked(self) -> list[tuple[int, str]]:
        """
        Rank all diagnoses by their match percentages (descending).
        Diagnoses with 0% match or ruled out by the user are excluded.
        """
        scores: list[tuple[int, str]] = []
        for issue in DIAGNOSTIC_RULES:
            if self.ruled_out(issue):
                continue
            _, _, percent = self.score_em(issue, self.observed_symptoms)
            if percent > 0:
                scores.append((percent, issue))

        # Stable ascending sort by match score, followed by reverse
        ascending = sorted(scores, key=lambda item: item[0])
        ascending.reverse()
        return ascending

    def confirmed(self) -> list[str]:
        """Find all diagnoses whose required symptoms are 100% present and not ruled out."""
        confirmed_issues: list[str] = []
        for issue in DIAGNOSTIC_RULES:
            if self.ruled_out(issue):
                continue
            _, missing, _ = self.score_em(issue, self.observed_symptoms)
            if not missing:
                confirmed_issues.append(issue)
        return confirmed_issues

    def partial_matches(self, limit: int = 3) -> list[tuple[int, str]]:
        """Return the top partial diagnosis matches (50% <= match < 100%)."""
        candidates = [
            (percent, issue)
            for percent, issue in self.ranked()
            if 50 <= percent < 100
        ]
        return candidates[: max(0, limit)]

    # -------------------------------------------------
    # 3. Explanation & follow-up question selection
    # -------------------------------------------------

    def explain(self, issue: str) -> dict | None:
        """Explain why a diagnosis matches the user's symptoms."""
        if issue not in ISSUE_DESCRIPTIONS:
            return None
        _, description = ISSUE_DESCRIPTIONS[issue]
        matched, missing, percent = self.score_em(issue, self.observed_symptoms)
        return {
            "description": description,
            "matched": matched,
            "missing": missing,
            "percentage": percent,
        }

    def first_unanswered(self, symptoms: list[str]) -> str | None:
        """Find the first symptom in `symptoms` that has neither been observed nor denied."""
        observed_set = set(self.observed_symptoms)
        denied_set = set(self.denied_symptoms)
        for symptom in symptoms:
            if symptom not in observed_set and symptom not in denied_set:
                return symptom
        return None

    def next_question_for(self) -> tuple[str, str] | None:
        """
        Select the next missing symptom to investigate by checking the top 3
        partial-match candidates until one has an unanswered required symptom.
        """
        for _, issue in self.partial_matches(3):
            _, missing, _ = self.score_em(issue, self.observed_symptoms)
            symptom = self.first_unanswered(missing)
            if symptom is not None:
                return issue, symptom
        return None

    def next_question(self) -> str:
        """Return the next symptom ID to ask about, or 'none' if finished."""
        if self.confirmed():
            return "none"
        target = self.next_question_for()
        if target is not None:
            return target[1]
        return "none"

    def why_ask(self, symptom: str) -> str | None:
        """Explain why the engine selected a particular symptom question."""
        for _, issue in self.partial_matches(3):
            _, missing, _ = self.score_em(issue, self.observed_symptoms)
            unanswered = self.first_unanswered(missing)
            if unanswered == symptom and issue in ISSUE_DESCRIPTIONS:
                return ISSUE_DESCRIPTIONS[issue][1]
        return None

    # -------------------------------------------------
    # 4. Recording observations & answers
    # -------------------------------------------------

    def add_observation(self, symptom: str) -> bool:
        """Add an observed symptom if valid and non-conflicting."""
        if symptom not in SYMPTOM_DESCRIPTIONS:
            return False
        if self.has_conflicting_observation(symptom):
            return False
        if symptom not in self.observed_symptoms:
            self.observed_symptoms.append(symptom)
        return True

    def record_answer(self, symptom: str, answer: str) -> bool:
        """Record a 'yes' or 'no' user answer for `symptom`."""
        if symptom not in SYMPTOM_DESCRIPTIONS:
            return False

        if answer == "yes":
            if self.has_conflicting_observation(symptom):
                return False
            if symptom in self.denied_symptoms:
                self.denied_symptoms.remove(symptom)
            return self.add_observation(symptom)

        if answer == "no":
            # A "no" is allowed even if the opposite symptom exists;
            # only an already observed symptom cannot be denied.
            if symptom in self.observed_symptoms:
                return False
            if symptom not in self.denied_symptoms:
                self.denied_symptoms.append(symptom)
            return True

        return False

    def clear_observations(self) -> None:
        """Clear all observed symptoms."""
        self.observed_symptoms.clear()

    def clear_session(self) -> bool:
        """Reset the current troubleshooting session."""
        self.clear_observations()
        self.denied_symptoms.clear()
        return True

    # -------------------------------------------------
    # 5. Engine API methods
    # -------------------------------------------------

    def api_reset(self) -> bool:
        return self.clear_session()

    def api_answer(self, symptom: str, answer: str) -> bool:
        return self.record_answer(symptom, answer)

    def api_add_symptom(self, symptom: str) -> bool:
        return self.record_answer(symptom, "yes")

    def api_results(self) -> list[tuple[int, str]]:
        confirmed_issues = self.confirmed()
        if confirmed_issues:
            return [(100, issue) for issue in confirmed_issues]
        return self.ranked()

    def api_confirmed(self) -> list[str]:
        return self.confirmed()

    def api_next_question(self) -> str:
        return self.next_question()

    def api_why_ask(self, symptom: str) -> str | None:
        return self.why_ask(symptom)

    def api_explain(self, issue: str) -> dict | None:
        return self.explain(issue)

    def api_actions(self, issue: str) -> list[str]:
        return diagnosis_action(issue)

    def api_observed(self) -> list[str]:
        return list(self.observed_symptoms)

    def api_denied(self) -> list[str]:
        return list(self.denied_symptoms)


# =================================================
# Session helper functions used by DiagnosticSession & CLI
# =================================================


def reset_session(engine: InferenceEngine) -> bool:
    """Reset the diagnostic session."""
    return engine.api_reset()


def answer_question(engine: InferenceEngine, symptom: str, answer: str) -> bool:
    """Record user answer ('yes' or 'no') to a symptom question."""
    if answer not in ("yes", "no"):
        raise ValueError("Answer must be 'yes' or 'no'.")
    return engine.api_answer(symptom, answer)


def get_next_question(engine: InferenceEngine) -> dict | None:
    """Get the next follow-up symptom question from the inference engine."""
    symptom = engine.api_next_question()
    if not symptom or symptom == "none":
        return None

    description = SYMPTOM_DESCRIPTIONS.get(symptom)
    if not description:
        return None

    return {
        "symptom_id": symptom,
        "question": description,
    }


def get_confirmed_diagnoses(engine: InferenceEngine) -> list[str]:
    """Retrieve confirmed diagnosis IDs from the inference engine."""
    return engine.api_confirmed()


def get_recommended_actions(engine: InferenceEngine, issue: str) -> list[str]:
    """Retrieve recommended actions for a diagnosis."""
    return engine.api_actions(issue)


def get_observed_symptoms(engine: InferenceEngine) -> list[str]:
    """Retrieve observed symptoms from the inference engine."""
    return engine.api_observed()


def get_denied_symptoms(engine: InferenceEngine) -> list[str]:
    """Retrieve denied symptoms from the inference engine."""
    return engine.api_denied()


def get_question_reason(engine: InferenceEngine, symptom: str) -> str | None:
    """Retrieve the reason for asking a symptom question."""
    return engine.api_why_ask(symptom)


def add_symptom(engine: InferenceEngine, symptom: str) -> bool:
    """Add a known symptom directly to the session."""
    return engine.api_add_symptom(symptom)


def get_explanation(engine: InferenceEngine, issue: str) -> dict | None:
    """Return explanation details for a diagnosis."""
    return engine.api_explain(issue)


def get_all_symptoms(engine: InferenceEngine | None = None) -> list[dict]:
    """Retrieve all symptom IDs and descriptions from the knowledge base."""
    return [
        {"Symptom": symptom_id, "Description": description}
        for symptom_id, description in SYMPTOM_DESCRIPTIONS.items()
    ]


def get_opposite_pairs(engine: InferenceEngine | None = None) -> list[dict]:
    """Retrieve opposite symptom pairs from the knowledge base."""
    return [{"A": a, "B": b} for a, b in OPPOSITE_PAIRS]


def submit_observations(engine: InferenceEngine, observations) -> dict:
    """Send confirmed observations to the inference engine."""
    submitted = []
    rejected = []

    for observation in observations:
        if observation.certainty != "confirmed":
            continue

        answer = "yes" if observation.polarity == "positive" else "no"

        accepted = answer_question(
            engine,
            observation.symptom_id,
            answer,
        )

        record = {
            "symptom_id": observation.symptom_id,
            "answer": answer,
        }

        if accepted:
            submitted.append(record)
        else:
            rejected.append(record)

    return {
        "submitted": submitted,
        "rejected": rejected,
    }


def get_diagnosis_details(engine: InferenceEngine) -> list[dict]:
    """Retrieve confirmed diagnoses with explanations and recommended actions."""
    issues = get_confirmed_diagnoses(engine)
    diagnoses = []

    for issue in issues:
        explanation = get_explanation(engine, issue)
        if explanation is None:
            continue

        actions = get_recommended_actions(engine, issue)

        diagnoses.append(
            {
                "issue": issue,
                "explanation": explanation["description"],
                "matched_symptoms": explanation["matched"],
                "missing_symptoms": explanation["missing"],
                "match_percentage": explanation["percentage"],
                "recommended_actions": actions,
            }
        )

    return diagnoses


if __name__ == "__main__":
    engine = InferenceEngine()
    reset_session(engine)
    symptoms = get_all_symptoms(engine)
    print(f"All symptoms: {len(symptoms)}")
