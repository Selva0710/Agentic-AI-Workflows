
from concurrent.futures import ThreadPoolExecutor


# AGENT 1: Advantages Agent

def advantages_agent(topic):

    return f"""
Advantages of {topic}:
- Saves time
- Improves efficiency
- Reduces manual work
"""


# AGENT 2: Disadvantages Agent

def disadvantages_agent(topic):

    return f"""
Disadvantages of {topic}:
- Can be expensive
- Requires maintenance
- May be complex
"""


# AGENT 3: Applications Agent

def applications_agent(topic):

    return f"""
Applications of {topic}:
- Education
- Healthcare
- Banking
"""


# PARALLEL WORKFLOW

def parallelization(topic):

    print("\nExecuting agents simultaneously...")

    with ThreadPoolExecutor(max_workers=3) as executor:

        future1 = executor.submit(advantages_agent, topic)

        future2 = executor.submit(disadvantages_agent, topic)

        future3 = executor.submit(applications_agent, topic)

        result1 = future1.result()
        result2 = future2.result()
        result3 = future3.result()

    print("\n--- FINAL COMBINED REPORT ---")

    final_report = result1 + result2 + result3

    print(final_report)

    return final_report


if __name__ == "__main__":

    topic = input("Enter a topic: ")

    if topic.strip():
        parallelization(topic)
    else:
        print("Enter a valid topic.")
