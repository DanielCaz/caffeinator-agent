import os
import time
import logging
import pytesseract  # type: ignore
from datetime import datetime
from strands import Agent, tool
from strands_tools import use_computer  # type: ignore
from strands.models import BedrockModel

os.environ["BYPASS_TOOL_CONSENT"] = "true"

pytesseract.pytesseract.tesseract_cmd = (
    "C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
)

logging.getLogger("strands").setLevel(logging.INFO)
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()],
)

programs = [
    {
        "name": "Microsoft Word",
        "path": "C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE",
    },
]


@tool
def current_time() -> str:
    """
    Get the current date and time as a formatted string.

    Returns:
        str: The current date and time in "YYYY-MM-DD HH:MM:SS" format.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool
def wait(seconds: int) -> str:
    """
    Wait for a specified number of seconds.

    Args:
        seconds (int): The number of seconds to wait.

    Returns:
        str: Confirmation message after waiting.
    """
    time.sleep(seconds)

    return f"Waited for {seconds} seconds."


@tool
def list_programs() -> str:
    """
    List available programs that can be opened.

    Returns:
        str: A formatted string listing available programs.
    """
    program_list = "\n".join([f"- {prog['name']}" for prog in programs])

    return f"Available programs:\n{program_list}"


@tool
def get_program_path(program_name: str) -> str:
    """
    Get the file path of a program by its name.

    Args:
        program_name (str): The name of the program.

    Returns:
        str: The file path of the program or an error message if not found.
    """
    for prog in programs:
        if prog["name"].lower() == program_name.lower():
            return prog["path"]

    return f"Program '{program_name}' not found."


agent = Agent(
    tools=[use_computer, current_time, wait, list_programs, get_program_path],
    model=BedrockModel(model_id="us.anthropic.claude-haiku-4-5-20251001-v1:0"),
    system_prompt="""
You are an advanced AI agent with access to various tools to assist users effectively.
When using the 'use_computer' tool, ensure to take screenshots before and after performing actions to verify their success.
""",
)

print("Chat with the agent (type 'q' to quit)")

while True:
    try:
        user_input = input("\nUser: ")

        print()

        if user_input.lower() == "q":
            print("Exiting chat.")
            break

        print("Agent: \n")
        agent(user_input)

        print()
    except KeyboardInterrupt:
        print("Exiting chat.")
        break
    except Exception as e:
        print(f"An error occurred: {e}")
