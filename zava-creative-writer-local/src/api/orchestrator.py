import json
import logging
from typing import Literal

from agents.editor import editor
from agents.product import product

# agents
from agents.researcher import researcher
from agents.writer import writer
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

types = Literal["message", "researcher", "marketing", "designer", "writer", "editor", "error", "partial"]

class Message(BaseModel):
    type: types
    message: str | dict | None
    data: list | dict = Field(default={})

    def to_json_line(self):
        return self.model_dump_json().replace("\n", "") + "\n"


class Task(BaseModel):
    research: str 
    products: str 
    assignment: str 

DEFAULT_LOG_LEVEL = 25

def log_output(*args):
    logger.log(DEFAULT_LOG_LEVEL, *args)


def start_message(type: types):
    return Message(
        type="message", message=f"Starting {type} agent task..."
    ).to_json_line()

def complete_message(type: types, result):
    return Message(
        type=type, message=f"Completed {type} task", data=result
    ).to_json_line()


def error_message(error: Exception):
    return Message(
        type="error", message=str(error), data={"error": str(error)}
    ).to_json_line()

def send_research(research_result):
    return json.dumps(("researcher", research_result)) + "\n"

def send_products(product_result):
    return json.dumps(("products", product_result)) + "\n"

def send_writer(full_result):
    return json.dumps(("writer", full_result)) + "\n"

def building_agents_message():
    return Message(
        type="message", message="Initializing Agent Service, please wait a few seconds..."
    ).to_json_line()

def create(research_context, product_context, assignment_context):
    
    feedback = "No Feedback"

    yield building_agents_message()

    yield start_message("researcher")
    research_result = researcher.research(research_context, feedback)
    yield complete_message("researcher", research_result)

    yield start_message("marketing")
    product_result = product.find_products(product_context)
    yield complete_message("marketing", product_result)

    yield start_message("writer")
    yield complete_message("writer", {"start": True})
    writer_result = writer.write(
        research_context,
        research_result,
        product_context,
        product_result,
        assignment_context,
        feedback,
    )

    full_result = " "
    for item in writer_result:
        full_result = full_result + f'{item}'
        yield complete_message("partial", {"text": item})

    processed_writer_result = writer.process(full_result)

    # send article to the designer, to generate an image for the blog
    # yield start_message("designer")
    # designer_response = designer.design(processed_writer_result['article'])
    # yield complete_message("designer", [f"Image stored in {designer_response}"])

    # Then send it to the editor, to decide if it's good or not
    yield start_message("editor")
    editor_response = editor.edit(processed_writer_result['article'], processed_writer_result["feedback"])

    yield complete_message("editor", editor_response)
    yield complete_message("writer", {"complete": True})

    retry_count = 0
    while(str(editor_response["decision"]).lower().startswith("revise")):
        yield Message(
            type="message", message=f"Sending editor feedback ({retry_count + 1})..."
        ).to_json_line()

        # Regenerate with feedback loop
        researchFeedback = (editor_response.get("researchFeedback") or "No Feedback")[:500]
        editorFeedback = (editor_response.get("editorFeedback") or "No Feedback")[:500]

        yield start_message("researcher")
        research_result = researcher.research(research_context, researchFeedback)
        yield complete_message("researcher", research_result)

        yield start_message("writer")
        yield complete_message("writer", {"start": True})
        writer_result = writer.write(research_context, research_result, product_context, product_result, assignment_context, editorFeedback)

        full_result = " "
        for item in writer_result:
            full_result = full_result + f'{item}'
            yield complete_message("partial", {"text": item})

        processed_writer_result = writer.process(full_result)

        # Then send it to the editor, to decide if it's good or not
        yield start_message("editor")
        editor_response = editor.edit(processed_writer_result['article'], processed_writer_result["feedback"])

        retry_count += 1
        yield complete_message("editor", editor_response)
        yield complete_message("writer", {"complete": True})

        if retry_count >= 2:
            break

    #these need to be yielded for calling evals from evaluate.evaluate
    yield send_research(research_result)
    yield send_products(product_result)
    yield send_writer(full_result) 

def test_create_article(research_context, product_context, assignment_context):
    for result in create(research_context, product_context, assignment_context):
        parsed_result = json.loads(result)
        if type(parsed_result) is dict:
            if parsed_result['type'] == 'researcher':
                print(parsed_result['data'])
            if parsed_result['type'] == 'marketing':
                print(parsed_result['data'])
            if parsed_result['type'] == 'editor':
                print(parsed_result['data'])
        if type(parsed_result) is list and parsed_result[0] == "writer":
            article = parsed_result[1]
            print(f'Article: {article}')
    
if __name__ == "__main__":
    research_context = "Can you find the latest DIY home improvement trends and weekend renovation projects?"
    product_context = "Can you use a selection of power tools and paints as context?"
    assignment_context = '''Write a fun and engaging article that includes the research and product information. 
    The article should be between 800 and 1000 words.
    Make sure to cite sources in the article as you mention the research not at the end.'''

    test_create_article(research_context=research_context, product_context=product_context, assignment_context=assignment_context)
