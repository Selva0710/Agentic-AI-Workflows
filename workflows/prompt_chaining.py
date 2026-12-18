
# AGENT 1: Content Generator

def content_generator(topic):

    content = (
        f"{topic} is an important concept. "
        f"It is widely used in different fields."
    )

    return content


# AGENT 2: Content Improver

def content_improver(content):

    improved_content = (
        content +
        " It helps improve efficiency, productivity "
        "and decision-making."
    )

    return improved_content


# WORKFLOW: Prompt Chaining

def prompt_chaining(topic):

    print("\n--- AGENT 1: CONTENT GENERATOR ---")

    output1 = content_generator(topic)
    print(output1)

    print("\n--- AGENT 2: CONTENT IMPROVER ---")

    output2 = content_improver(output1)
    print(output2)

    print("\nFINAL OUTPUT:")
    print(output2)

    return output2


if __name__ == "__main__":

    topic = input("Enter a topic: ")

    if topic.strip():
        prompt_chaining(topic)
    else:
        print("Enter a valid topic.")
