# Caffeinator Agent

Caffeinator Agent is an advanced AI assistant built using the [Strands](https://github.com/strands-ai/strands) framework. It is designed to interact with your computer, manage applications, and perform various utility tasks using Anthropic's Claude models via Amazon Bedrock.

## Features

- **Computer Interaction**: Capable of performing actions on your computer using the `use_computer` tool.
- **Program Management**: Can list available programs and retrieve their executable paths (currently configured for Microsoft Word).
- **Utilities**: Includes tools for checking the current time and pausing execution.
- **OCR Capabilities**: Integrated with Tesseract OCR for text recognition.

## Prerequisites

- **Python**: Version 3.12 or higher.
- **Tesseract OCR**: Must be installed on your system. The agent expects the executable at `C:\Program Files\Tesseract-OCR\tesseract.exe`.
- **AWS Credentials**: Access to Amazon Bedrock is required. Ensure your environment is configured with valid AWS credentials.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd caffeinator-agent
    ```

2.  **Install dependencies:**
    This project uses `uv` for dependency management.
    ```bash
    uv sync
    ```

## Usage

To start the agent, run the `main.py` script:

```bash
python main.py
```

Once running, you can chat with the agent directly in the terminal. Type your instructions, and the agent will use its available tools to assist you.

Type `q` to quit the application.

## Configuration

### Adding Programs

You can configure the list of available programs by modifying the `programs` list in `main.py`:

```python
programs = [
    {
        "name": "Microsoft Word",
        "path": "C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE",
    },
    # Add more programs here
]
```

### Tesseract Path

If your Tesseract installation is in a different location, update the path in `main.py`:

```python
pytesseract.pytesseract.tesseract_cmd = (
    "C:\\Path\\To\\Your\\tesseract.exe"
)
```
