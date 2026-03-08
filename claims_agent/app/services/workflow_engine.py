def get_initial_state(network: str) -> str:
    """
    Initial workflow state for a network case.
    """
    return "submitted"

def get_next_steps(network: str, reason_code: str) -> list:
    """
    Return next steps based on network and reason code.
    """
    if network == "visa":
        return ["Provide required evidence", "Await Visa review"]

    if network == "mastercard":
        return ["Upload supporting documents", "Await DRS review"]

    return ["No workflow available"]