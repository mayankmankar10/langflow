# Project Overview

This is a personal fitness tool built with Streamlit. It helps users track their personal data, set fitness goals, and get AI-powered recommendations for their macros (calories, protein, fat, and carbs). The application uses LangFlow for its AI capabilities and AstraDB for data storage.

## Key Technologies

*   **Frontend:** Streamlit
*   **AI:** LangFlow
*   **Database:** AstraDB

## Architecture

The application is structured as follows:

*   `main.py`: The main Streamlit application file. It defines the user interface and handles user interactions.
*   `ai.py`: This module integrates with the LangFlow API to provide AI-powered features, such as macro generation and answering user questions.
*   `db.py`: This module handles the connection to the AstraDB database and provides access to the data collections.
*   `profiles.py`: This module defines the data models for user profiles and notes, and provides functions for creating, retrieving, and updating user data.
*   `form_submit.py`: This module contains functions for handling form submissions, such as updating personal information and adding notes.
*   `.env`: This file stores the environment variables, including the API tokens for LangFlow and AstraDB.

## Building and Running

To run this project, you need to have Python and the required packages installed.

1.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up environment variables:**

    Create a `.env` file in the root directory and add the following variables:

    ```
    LANGFLOW_TOKEN=<your_langflow_api_token>
    ASTRA_ENDPOINT=<your_astra_db_endpoint>
    ASTRA_DB_APPLICATION_TOKEN=<your_astra_db_application_token>
    ```

3.  **Run the application:**

    ```bash
    streamlit run main.py
    ```

    *TODO: A `requirements.txt` file is missing. The user should be prompted to create one based on the imports in the Python files.*

## Development Conventions

*   The code follows a modular structure, with different functionalities separated into different files.
*   The application uses the `dotenv` library to manage environment variables, which is a good practice for keeping secrets out of the code.
*   The `streamlit` library is used for creating the user interface, which allows for rapid development of interactive web applications.
