# Project Folder Structure and Setup.py

## 1. Project Folder Structure

The project **Customer Behaviour, Purchase Value & Repeat-Purchase Analytics Automation** uses a structured folder organisation. The purpose is to keep the code organised, make development easier, and separate different responsibilities.

### 2. Purpose of Each Folder and File

- **dataset/** – Stores the original and prepared datasets used in the project.

- **app.py** – The main application file. It will contain the Streamlit user interface.

- **setup.py** – Automatically creates the initial project folder structure, including folders and empty Python files.

- **database/** – Contains files related to PostgreSQL database operations.
  - `connection.py` – Establishes a connection between Python and PostgreSQL.
  - `queries.py` – Stores reusable SQL queries.
  - `__init__.py` – Marks the folder as a Python package.

- **services/** – Contains the main business logic of the application.
  - `data_validation.py` – Checks whether newly entered purchase data is valid.
  - `data_cleaning.py` – Handles data cleaning and formatting.
  - `purchase_service.py` – Handles purchase-related operations, such as inserting new purchase records.

- **scripts/** – Contains separate Python scripts for database-related tasks.
  - `test_connection.py` – Tests the PostgreSQL database connection.
  - `verify_tables.py` – Checks whether the required database tables exist.

- **logs/** – Stores application activity, execution details, and error logs.

- **tests/** – Contains automated test files to check whether application functions work correctly.
  - `test_validation.py` – Tests the data validation functions.

- **.env** – Stores database configuration details, such as the host, port, database name, username, and password.

- **.gitignore** – Specifies files and folders that should not be uploaded to GitHub, such as passwords, temporary files, and unnecessary data files.

- **requirements.txt** – Contains the list of Python libraries required to run the project.

- **README.md** – Provides project information, objectives, installation instructions, and usage details.

## 3. Purpose of setup.py

The `setup.py` file is used to create the initial project structure automatically.

Instead of manually creating every folder and Python file, we use this Python script to automate the process.

It performs three main tasks:

1. **Define the project location:** Identifies the main project directory where all folders and files will be created.
2. **Create folders:** Automatically creates the required folders, such as database, services, scripts, logs, and tests.
3. **Create files:** Automatically creates the required Python files and configuration files.

We execute the script using the following terminal command:

`python setup.py`

After execution, the complete project folder structure is created automatically.

**Note:** The `setup.py` file only creates the initial folders and files. It does not configure the PostgreSQL connection, import datasets, or execute the automation process.

## 4. Planned Project Workflow

The application will follow a layered structure:

1. **Streamlit Application:** Provides the user interface through `app.py`.
2. **Services Layer:** Handles data validation, data cleaning, and purchase-related operations.
3. **Database Layer:** Manages PostgreSQL connections and executes SQL queries.
4. **PostgreSQL Database:** Stores the purchase records and customer profile information.

The main purpose of this structure is to make the application organised, maintainable, and easier to expand in the future.