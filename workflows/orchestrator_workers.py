
# WORKER 1

def introduction_worker(topic):

    return f"Introduction: {topic} is an important subject."


# WORKER 2

def benefits_worker(topic):

    return f"Benefits: {topic} improves efficiency and productivity."


# WORKER 3

def challenges_worker(topic):

    return f"Challenges: {topic} may require resources and maintenance."


# ORCHESTRATOR AGENT

def orchestrator_agent(topic):

    print("\nOrchestrator received the task:", topic)

    # Break the main task into subtasks

    tasks = [
        introduction_worker,
        benefits_worker,
        challenges_worker
    ]

    results = []

    # Assign tasks to workers

    for worker in tasks:

        result = worker(topic)

        results.append(result)

        print("\nWorker completed:", result)

    # Combine worker outputs

    final_report = "\n".join(results)

    print("\n--- FINAL REPORT ---")
    print(final_report)

    return final_report


if __name__ == "__main__":

    topic = input("Enter a topic: ")

    if topic.strip():
        orchestrator_agent(topic)
    else:
        print("Enter a valid topic.")
