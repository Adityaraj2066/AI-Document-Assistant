class DocumentAgent:
    def __init__(self, summarizer):
        self.summarizer = summarizer

    def decide_action(self, text: str) -> str:
        """
        Agent decision logic:
        decides what to do with the document
        """
        if len(text) > 300:
            return "summarize"
        else:
            return "skip"

    def act(self, text: str) -> str:
        action = self.decide_action(text)

        if action == "summarize":

            # Step 1: preprocess text
            cleaned_text = self.summarizer.preprocess_text(text)

            # Step 2: split into chunks
            chunks = self.summarizer.chunk_text(cleaned_text)

            # Step 3: summarize each chunk
            summaries = []

            for chunk in chunks:
                summary = self.summarizer.summarize_text(chunk)
                summaries.append(summary)

            # Step 4: combine summaries
            final_summary = " ".join(summaries)

            return final_summary

        return "Text is short. No summarization needed."