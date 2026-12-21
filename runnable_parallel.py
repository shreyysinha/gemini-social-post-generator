import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, request
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import GoogleModelNotFoundError

load_dotenv(Path(__file__).with_name(".env"))

app = Flask(__name__)


def generate_posts(topic: str) -> dict[str, str]:
    """Generate a tweet and a LinkedIn post about the supplied topic."""
    topic = topic.strip()
    if not topic:
        raise ValueError("Enter a topic to generate posts.")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "replace_with_your_rotated_gemini_api_key":
        raise RuntimeError("Add a Gemini API key to GEMINI_API_KEY in the .env file.")

    model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    parser = StrOutputParser()

    parallel_chain = RunnableParallel(
        tweet=PromptTemplate.from_template(
            "Write a concise, engaging tweet about {topic}."
        )
        | model
        | parser,
        linkedin=PromptTemplate.from_template(
            "Write a professional LinkedIn post about {topic}. "
            "Use a clear, engaging tone."
        )
        | model
        | parser,
    )

    return parallel_chain.invoke({"topic": topic})


@app.route("/", methods=["GET", "POST"])
def index():
    topic = ""
    posts = None
    error = None

    if request.method == "POST":
        topic = request.form.get("topic", "").strip()
        try:
            posts = generate_posts(topic)
        except (RuntimeError, ValueError, GoogleModelNotFoundError) as exc:
            error = str(exc)

    return render_template("index.html", topic=topic, posts=posts, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

