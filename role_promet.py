import patterns

def generate_prompt(user_code, pattern_name):
    # Fetch the specific pattern data
    data = patterns.PATTERN_LIBRARY.get(pattern_name)

    return f"""
    ### ROLE: Senior Java Architect
    ### TASK: Refactor code using the {pattern_name.upper()} pattern.

    ### CONTEXT (CODE SMELL):
    {data['smell']}

    ### FEW-SHOT EXAMPLE:
    INPUT: {data['example_input']}
    REFACTORED: {data['example_output']}

    ### CURRENT TASK:
    Now, refactor the following code:
    {user_code}

    ### FINAL INSTRUCTION:
    Return only the refactored Java code.
    At the end of your response, write 'Rationale:' followed by a one-sentence explanation of why you chose this pattern.
    """

