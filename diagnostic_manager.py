from symptom_extractor import (
    CLARIFICATION_MARKER,
    INVALID_INPUT_MESSAGE,
    MAX_CLARIFICATION_ROUNDS,
    MAX_INPUT_CHARS,
    UNSUPPORTED_MESSAGE,
    create_gemini_client,
    extract_observations,
    validate_input_text,
    validate_observations,
    confirm_observations,
)

from inference_engine import (
    InferenceEngine,
    reset_session,
    get_all_symptoms,
    get_opposite_pairs,
    submit_observations,
    answer_question,
    get_next_question,
    get_diagnosis_details,
    get_observed_symptoms,
    get_denied_symptoms,
)


class DiagnosticSession:
    """Manages one complete C++ Programming Error Advisor diagnostic session."""

    def __init__(self, client=None):
        self.client = client or create_gemini_client()

        self.engine = None

        self.available_symptoms = []
        self.valid_symptoms = set()
        self.opposite_pairs = []

        self.user_input = ""
        self.input_history = []
        self.clarification_attempts = 0

        self.extraction_result = None
        self.decisions = {}

        self.submission = None
        self.started = False

    # -------------------------------------------------
    # 1. Start and close the inference engine session
    # -------------------------------------------------

    def start(self):
        """Initialize the Python inference engine and load the knowledge base."""

        if self.started:
            return True

        try:
            self.engine = InferenceEngine()

            if not reset_session(self.engine):
                raise RuntimeError("Could not reset the inference engine session.")

            self.available_symptoms = get_all_symptoms(self.engine)

            self.valid_symptoms = {
                item["Symptom"] for item in self.available_symptoms
            }

            self.opposite_pairs = get_opposite_pairs(self.engine)

            self.started = True

            return True

        except Exception:
            self.close()
            raise

    def close(self):
        """Safely close the inference engine session."""

        self.engine = None
        self.started = False

    def _require_started(self):
        if not self.started or self.engine is None:
            raise RuntimeError("Diagnostic session has not been started.")

    # -------------------------------------------------
    # 2. Reset diagnostic state
    # -------------------------------------------------

    def reset(self):
        """Start a fresh diagnosis session."""

        self._require_started()

        if not reset_session(self.engine):
            raise RuntimeError("Could not reset the diagnostic session.")

        self.user_input = ""
        self.input_history = []
        self.clarification_attempts = 0
        self.extraction_result = None
        self.decisions = {}
        self.submission = None

        return {"status": "ready"}

    # -------------------------------------------------
    # 3. Extract and validate symptoms
    # -------------------------------------------------

    def analyze_problem(self, user_input):
        """Analyze the user's initial problem description."""

        self._require_started()

        is_valid, error_kind, message = validate_input_text(
            user_input,
            is_clarification=False,
        )
        if not is_valid:
            return {
                "status": "error" if error_kind == "empty" else "invalid_input",
                "message": message,
            }

        cleaned_input = user_input.strip()
        self.reset()
        self.user_input = cleaned_input
        self.input_history = [cleaned_input]
        self.clarification_attempts = 1

        return self._extract_and_evaluate(is_clarification=False)

    def answer_clarification(self, clarification):
        """Add clarification and repeat symptom extraction."""

        self._require_started()

        if self.extraction_result is None:
            raise RuntimeError("There is no pending clarification.")

        if not self.extraction_result.needs_clarification:
            raise RuntimeError("Clarification is not currently required.")

        if self.clarification_attempts >= MAX_CLARIFICATION_ROUNDS:
            return {
                "status": "clarification_limit",
                "message": (
                    "The problem still needs clarification. "
                    "Please try again with more details."
                ),
            }

        is_valid, error_kind, message = validate_input_text(
            clarification,
            is_clarification=True,
        )
        if not is_valid:
            return {
                "status": "error" if error_kind == "empty" else "invalid_input",
                "message": message,
            }

        cleaned_clarification = clarification.strip()

        if cleaned_clarification.casefold() in {
            item.casefold() for item in self.input_history
        }:
            self.clarification_attempts += 1
            if self.clarification_attempts >= MAX_CLARIFICATION_ROUNDS:
                return {
                    "status": "clarification_limit",
                    "message": (
                        "The problem still needs clarification. "
                        "Please try again with more details."
                    ),
                }
            return {
                "status": "clarification",
                "question": (
                    "That repeats what was already provided. Please add new observable details, "
                    "such as the compiler/linker message or whether the issue happens at compile time, link time, or runtime."
                ),
            }

        if (
            len(self.user_input) + len(CLARIFICATION_MARKER) + len(cleaned_clarification)
            > MAX_INPUT_CHARS * 2
        ):
            return {
                "status": "invalid_input",
                "message": (
                    "Combined problem description and clarifications exceed the maximum supported length. "
                    "Please start a new diagnosis with a concise summary."
                ),
            }

        self.user_input += CLARIFICATION_MARKER + cleaned_clarification
        self.input_history.append(cleaned_clarification)
        self.clarification_attempts += 1

        return self._extract_and_evaluate(is_clarification=True)

    def _extract_and_evaluate(self, is_clarification: bool = False):
        """Run Gemini extraction and Python validation."""

        result = extract_observations(
            self.user_input,
            self.available_symptoms,
            self.client,
            is_clarification=is_clarification,
        )

        result = validate_observations(
            result,
            self.user_input,
            self.valid_symptoms,
            self.opposite_pairs,
        )

        self.extraction_result = result

        if result.coverage_status == "invalid_input":
            return {
                "status": "invalid_input",
                "message": INVALID_INPUT_MESSAGE,
            }

        if result.coverage_status == "unsupported":
            return {
                "status": "unsupported",
                "message": UNSUPPORTED_MESSAGE,
            }

        if result.needs_clarification:
            if self.clarification_attempts >= MAX_CLARIFICATION_ROUNDS:
                return {
                    "status": "clarification_limit",
                    "message": (
                        "The problem still needs clarification. "
                        "Please try again with more details."
                    ),
                }

            return {
                "status": "clarification",
                "question": (
                    result.clarification_question
                    or "Could you describe the compiler error or C++ behavior in more detail?"
                ),
            }

        if result.coverage_status == "unclear":
            return {
                "status": "unclear",
                "message": (
                    "The problem is still unclear. Please provide more information."
                ),
            }

        if not result.observations:
            return {
                "status": "no_observations",
                "message": (
                    "No valid symptoms were extracted. No diagnosis can be made."
                ),
            }

        self.decisions = {}

        return self._process_confirmations({})

    # -------------------------------------------------
    # 4. Confirm uncertain observations
    # -------------------------------------------------

    def confirm_pending_observations(self, decisions):
        """Process the user's confirmation decisions."""

        self._require_started()

        if self.extraction_result is None:
            raise RuntimeError("There are no observations to confirm.")

        self.decisions.update(decisions)

        return self._process_confirmations(self.decisions)

    def _process_confirmations(self, decisions):
        confirmed_observations, pending = confirm_observations(
            self.extraction_result,
            decisions,
        )

        if pending:
            return {
                "status": "confirmation",
                "observations": [observation.model_dump() for observation in pending],
            }

        if not confirmed_observations:
            return {
                "status": "no_confirmed_observations",
                "message": ("No symptoms were confirmed. No diagnosis can be made."),
            }

        return self._submit_to_engine(confirmed_observations)

    # -------------------------------------------------
    # 5. Submit observations to inference engine
    # -------------------------------------------------

    def _submit_to_engine(self, observations):

        submission = submit_observations(
            self.engine,
            observations,
        )

        self.submission = submission

        if not submission["submitted"]:
            return {
                "status": "submission_failed",
                "submitted": [],
                "rejected": submission["rejected"],
                "message": (
                    "The inference engine did not accept any observations. No diagnosis can be made."
                ),
            }

        return {
            "status": "followup",
            "submitted": submission["submitted"],
            "rejected": submission["rejected"],
            "question": get_next_question(self.engine),
        }

    # -------------------------------------------------
    # 6. Handle inference engine follow-up questions
    # -------------------------------------------------

    def get_followup_question(self):
        """Retrieve the next unanswered diagnostic question."""

        self._require_started()

        return get_next_question(self.engine)

    def answer_followup(self, symptom_id, answer):
        """Submit a yes/no answer to a diagnostic question."""

        self._require_started()

        if not isinstance(symptom_id, str) or not symptom_id.strip():
            raise ValueError("Symptom ID must be a non-empty string.")

        if not isinstance(answer, str):
            raise ValueError("Answer must be 'yes' or 'no'.")

        answer = answer.strip().lower()

        if answer not in ("yes", "no"):
            raise ValueError("Answer must be 'yes' or 'no'.")

        accepted = answer_question(
            self.engine,
            symptom_id,
            answer,
        )

        if not accepted:
            return {
                "status": "error",
                "message": "The inference engine could not record that answer.",
            }

        next_question = get_next_question(self.engine)

        if next_question is None:
            return {
                "status": "results_ready",
            }

        return {
            "status": "followup",
            "question": next_question,
        }

    # -------------------------------------------------
    # 7. Retrieve final diagnoses
    # -------------------------------------------------

    def get_results(self):
        """Return diagnoses, symptoms and recommended actions."""

        self._require_started()

        diagnoses = get_diagnosis_details(self.engine)

        if not diagnoses:
            return {
                "status": "no_diagnosis",
                "message": "No diagnosis was confirmed.",
            }

        return {
            "status": "completed",
            "diagnoses": diagnoses,
            "observed_symptoms": get_observed_symptoms(self.engine),
            "denied_symptoms": get_denied_symptoms(self.engine),
        }
