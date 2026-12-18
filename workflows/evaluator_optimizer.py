
# AGENT 1: CONTENT GENERATOR

def generator_agent(topic):

    return f"{topic} is useful."


# AGENT 2: EVALUATOR

def evaluator_agent(content):

    feedback = []

    if len(content.split()) < 15:
        feedback.append("Content is too short.")

    if "because" not in content.lower():
        feedback.append("Add an explanation using because.")

    if len(feedback) == 0:
        return True, "Content meets the basic criteria."

    return False, " ".join(feedback)


# AGENT 3: OPTIMIZER

def optimizer_agent(content, feedback):

    improved_content = (
        content +
        " This is important because it helps improve "
        "efficiency and solve practical problems."
    )

    return improved_content


# EVALUATOR-OPTIMIZER WORKFLOW

def evaluator_optimizer(topic):

    content = generator_agent(topic)

    max_attempts = 3

    for attempt in range(max_attempts):

        print(f"\n--- EVALUATION {attempt + 1} ---")

        passed, feedback = evaluator_agent(content)

        print("Feedback:", feedback)

        if passed:

            print("\nContent approved!")
            break

        print("\nOptimizer is improving the content...")

        content = optimizer_agent(content, feedback)

    else:
        print("\nMaximum attempts reached.")

    print("\nFINAL CONTENT:")
    print(content)

    return content


if __name__ == "__main__":

    topic = input("Enter a topic: ")

    if topic.strip():
        evaluator_optimizer(topic)
    else:
        print("Enter a valid topic.")
