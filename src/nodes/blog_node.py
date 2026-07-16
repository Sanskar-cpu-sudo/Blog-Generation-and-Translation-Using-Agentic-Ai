from src.states.blogstate import BlogState
from langchain_core.messages import SystemMessage, HumanMessage
from src.states.blogstate import Blog


class BlogNode:
    """
    A class to represent the blog node.
    """

    def __init__(self, llm):
        self.llm = llm

    def title_creation(self, state: BlogState):
        """
        Create the blog title.
        """
        if "topic" in state and state["topic"]:
            prompt = f"""
You are an expert blog content writer.

Generate a creative, SEO-friendly blog title for the topic:

Topic: {state["topic"]}

Return ONLY the title.
"""

            response = self.llm.invoke(prompt)

            return {
                "blog": {
                    "title": response.content.strip()
                }
            }

    def content_generation(self, state: BlogState):
        """
        Generate blog content.
        """

        prompt = f"""
You are an expert blog writer.

Write a detailed blog on:

Topic: {state["topic"]}

Requirements:
- Use Markdown formatting.
- Use headings and subheadings.
- Include an introduction.
- Include detailed explanations.
- Include a conclusion.
"""

        response = self.llm.invoke(prompt)

        return {
            "blog": {
                "title": state["blog"]["title"],
                "content": response.content
            }
        }

    def translation(self, state: BlogState):
        """
        Translate both title and content.
        """

        prompt = f"""
You are a professional translator.

Translate the following blog into {state["current_language"]}.

Rules:
- Translate BOTH the title and content.
- Preserve Markdown formatting.
- Do not add or remove information.
- Return only the translated title followed by the translated content.

TITLE:
{state["blog"]["title"]}

CONTENT:
{state["blog"]["content"]}
"""

        messages = [
            SystemMessage(
                content="You are an expert translator."
            ),
            HumanMessage(content=prompt)
        ]

        response = self.llm.invoke(messages)

        translated_text = response.content.strip()

        # Split first line as title
        lines = translated_text.split("\n", 1)

        translated_title = lines[0].replace("#", "").strip()

        translated_content = (
            lines[1].strip()
            if len(lines) > 1
            else translated_text
        )

        return {
            "blog": {
                "title": translated_title,
                "content": translated_content
            }
        }

    def route(self, state: BlogState):
        return {
            "current_language": state["current_language"]
        }

    def route_decision(self, state: BlogState):

        if state["current_language"] == "hindi":
            return "hindi"

        elif state["current_language"] == "french":
            return "french"

        return state["current_language"]