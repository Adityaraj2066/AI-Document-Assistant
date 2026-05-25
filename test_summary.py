from openai_summarize.openai_summarize import OpenAISummarize

if __name__ == "__main__":
    text = """
    Artificial Intelligence is transforming software development by enabling automation,
    intelligent decision-making, and productivity improvements. Agentic AI systems go beyond
    simple prompt-based interactions by planning tasks, invoking tools, and iterating on results.
    These systems are particularly useful for automating repetitive and low-value work such as
    documentation generation, data analysis, and code refactoring. As a result, engineers can
    focus more on complex problem-solving and innovation.
    """

    summarizer = OpenAISummarize()

    # 👇 IMPORTANT: agent-based call
    result = summarizer.process_document(text)

    print("\n--- AGENT OUTPUT ---\n")
    print(result)
