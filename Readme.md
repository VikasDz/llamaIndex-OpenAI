# LLAMA-INDEX PROJECT

This project uses **LlamaIndex** and **OpenAI** to build and query LLM-powered applications.
A dedicated Python virtual environment is used to isolate dependencies.

---

## Project Structure

```
LLAM-INDEX/
│── devops/
│   └── main.py
│── llamaindex/
│── .env
│── activate_llamaindex.ps1
│── prompt.py
│── Readme.md
│── requirements.txt
```

---

## Prerequisites

* Python 3.8 or higher
* PowerShell (for Windows environment activation script)
* An OpenAI API key (stored in `.env`)

---

## Setup Instructions

### 1. Create Virtual Environment

```sh
python -m venv llamaindex
```

### 2. Activate Virtual Environment (Windows PowerShell)

```sh
llamaindex\Scripts\activate
```

Or run the provided activation script:

```sh
.\activate_llamaindex.ps1
```

### 3. Upgrade pip

```sh
python -m pip install --upgrade pip
```

### 4. Install Dependencies

```sh
pip install llama-index openai
```

Or install from `requirements.txt`:

```sh
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add the following:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## Running the Project

```sh
python prompt.py
```
---

## Git Ignore Recommendation

If using Git, add the following to `.gitignore`:

```
/llamaindex/
.env
```

---

## Notes

* Ensure your VS Code interpreter is set to the virtual environment inside `llamaindex/Scripts/python.exe`.
* The project relies on external API calls, so make sure the `.env` file contains a valid key.

---

## License

This project is licensed under the MIT License (or update if needed).

---

## Contribution

Pull requests and improvements are welcome.

---
