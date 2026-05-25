from transformers import pipeline
from .agent import DocumentAgent
import re


class OpenAISummarize:
    def __init__(self, openai_key=None):
        # Offline summarizer using HuggingFace BART
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn"
        )

    def preprocess_text(self, text: str) -> str:
        """
        Preprocess document text:
        - removes extra spaces
        - cleans line breaks
        """
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def chunk_text(self, text: str, chunk_size=400):
        """
        Split large document into smaller chunks
        for efficient summarization
        """
        words = text.split()
        chunks = []

        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)

        return chunks

    def summarize_text(self, text: str) -> str:
        """
        Low-level AI tool:
        Performs summarization
        """
        result = self.summarizer(
            text,
            max_length=130,
            min_length=30,
            do_sample=False
        )

        return result[0]["summary_text"]

    def process_document(self, text: str) -> str:
        """
        Agent-based document processing
        """
        agent = DocumentAgent(self)
        return agent.act(text)