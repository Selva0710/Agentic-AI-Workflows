
# AGENT 1: Technical Agent

def technical_agent(question):

    return (
        f"Technical Agent: {question} "
        "requires programming or technology knowledge."
    )


# AGENT 2: Business Agent

def business_agent(question):

    return (
        f"Business Agent: {question} "
        "is related to business and management."
    )


# AGENT 3: General Agent

def general_agent(question):

    return (
        f"General Agent: {question} "
        "is a general knowledge question."
    )


# ROUTER AGENT

def router_agent(question):

    text = question.lower()

    if any(word in text for word in
           ["python", "programming", "software", "computer"]):

        category = "technical"

    elif any(word in text for word in
             ["business", "sales", "profit", "company", "marketing"]):

        category = "business"

    else:
        category = "general"

    print("\nDetected Category:", category)

    if category == "technical":
        result = technical_agent(question)

    elif category == "business":
        result = business_agent(question)

    else:
        result = general_agent(question)

    print("\nFINAL OUTPUT:")
    print(result)

    return category, result


if __name__ == "__main__":

    question = input("Enter your question: ")

    if question.strip():
        router_agent(question)
    else:
        print("Enter a valid question.")
