# Issues Summary

This document summarizes the issues that were identified and resolved in the Streamlit application.

## 1. `ValueError`: Datetime Without Timezone Information

*   **File:** `form_submit.py`
*   **Issue:** The application was throwing a `ValueError` because it was attempting to save a `datetime` object to the database without timezone information.
*   **Resolution:** The `datetime` object is now created with UTC timezone information using `datetime.now(timezone.utc)`.

## 2. `DataAPIResponseException`: Embedding Service Not Configured

*   **File:** `form_submit.py`
*   **Issue:** The application was throwing a `DataAPIResponseException` with the error `EMBEDDING_SERVICE_NOT_CONFIGURED`. This was caused by the `add_note` function attempting to use the `$vectorize` feature when inserting a new note. While the Langflow workflow uses an embedding model for searching, the `notes` collection itself was not configured for automatic vectorization on insertion.
*   **Resolution:** The `$vectorize` field was removed from the `new_note` dictionary in the `add_note` function. This prevents the application from attempting to vectorize the note data upon insertion, which aligns with the workflow where vectorization is handled during the search phase.

## 3. `requests.exceptions.HTTPError`: 500 Internal Server Error and Authentication Error

*   **Files:** `main.py`, `ai.py`
*   **Issue:** The application is receiving a `500 Internal Server Error` from the Langflow API. Further investigation revealed a more specific error: `no bearer token in request`. This indicates that the API requests are being sent without the required authentication token.
*   **Resolution:** The immediate fix is to ensure that the API requests sent from `ai.py` include the necessary `Authorization` header with the bearer token. This involves modifying the `run_flow` function to correctly retrieve and include the API token in the request headers.

## 4. `requests.exceptions.HTTPError`: 500 Internal Server Error (Astra DB Connection)

*   **Files:** `ai.py`, `db.py`
*   **Issue:** The application is receiving a `500 Internal Server Error` from the Langflow API, with the specific error message: `Error fetching database object: Either 'api_endpoint' or 'id' must be supplied.` This indicates that the Astra DB component within the Langflow workflow is not being initialized with the required connection details.
*   **Resolution:** The `ask_ai` function in `ai.py` was modified to pass the `ASTRA_ENDPOINT` environment variable to the Langflow workflow via the `tweaks` parameter. This ensures that the Astra DB component within the workflow is initialized with the correct API endpoint, resolving the connection error.

## 5. `requests.exceptions.HTTPError`: 500 Internal Server Error (Astra DB Collection Name)

*   **Files:** `ai.py`
*   **Issue:** The application is receiving a `500 Internal Server Error` from the Langflow API, with the specific error message: `The command used the unsupported Collection name: ''`. This indicates that the Astra DB component within the Langflow workflow is not being provided with a collection name.
*   **Resolution:** The `ask_ai` function in `ai.py` was modified to pass the collection name (`notes`) to the Langflow workflow via the `tweaks` parameter. This ensures that the Astra DB component attempts to connect to the correct collection.
