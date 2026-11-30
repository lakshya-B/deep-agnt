import re


def judge(llm, question, answer):
    """Score `answer` against `question` from 1 (useless) to 5 (excellent)."""
    prompt = f"Score {answer} against {question} using this scoring rubric: 1 =Completely incorrect 2 = Mostly incorrect 3 = Partially correct 4 = Correct with minor omissions 5 = Fully correct"
    response = llm.ask(prompt, max_tokens = 10)
    first_digit = re.search(r'[1-5]', response)
    clamped_ans = max(1, min(5, int(first_digit.group())))
    return clamped_ans



