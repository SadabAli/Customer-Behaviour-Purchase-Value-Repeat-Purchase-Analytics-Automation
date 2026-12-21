# Customer Behaviour, Purchase Value & Repeat-Purchase Analytics Automation

A Python, Streamlit, and PostgreSQL-based application for managing purchase records, automating data validation and purchase value calculations, updating customer profiles using RFM analysis, and integrating with Power BI.

## Project Overview

This project is an extension of my **Customer Behaviour, Purchase Value & Repeat-Purchase Analytics** project.

The original project focused on analysing historical purchase data to understand customer behaviour, purchase value, and repeat-purchase patterns.

To take the project further, I developed an application that allows users to enter new purchase information, validate the data, and store purchase records directly in a PostgreSQL database.

The application uses Neon PostgreSQL as its cloud database and connects to Power BI for dashboard reporting and analysis.

## Key Features

- **Purchase Data Entry:** Enter new purchase information through a Streamlit application.
- **Data Validation:** Validate user inputs before inserting records into the database.
- **Data Cleaning:** Apply data cleaning and preparation processes.
- **Automatic Purchase Value Calculation:** Calculate purchase value using unit price and quantity.

  `Purchase Value = Purchase Price Per Unit × Quantity`

- **PostgreSQL Integration:** Store purchase records in a PostgreSQL database.
- **Cloud Database:** Use Neon PostgreSQL to store and manage application data.
- **Record Source Identification:** Keep historical purchase records separate from new application entries using a `record_source` column.
- **Customer Profile Updates:** Refresh customer-level purchase metrics.
- **RFM Analysis:** Calculate Recency, Frequency, and Monetary values, assign RFM scores, and classify customer segments.
- **Power BI Integration:** Connect the database to Power BI to build dashboards and track updated metrics.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and data processing |
| PostgreSQL | Database management |
| Neon | Cloud PostgreSQL database |
| Streamlit | Web application interface |
| Pandas | Data manipulation and processing |
| SQL | Database queries and customer profile calculations |
| Power BI | Data visualization and dashboard reporting |
| DAX | Power BI measures and KPIs |
| Git & GitHub | Version control and project management |

## Project Structure

```text
Customer-Behaviour-Purchase-Value-Repeat-Purchase-Analytics-Automation/
│
├── app.py
├── setup.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── database/
│   ├── connection.py
│   └── queries.py
│
├── services/
│   ├── data_validation.py
│   ├── data_cleaning.py
│   ├── purchase_service.py
│   ├── rfm_service.py
│   └── customer_profile_service.py
│
├── scripts/
├── tests/
├── logs/
└── dataset/
```

*Note: The dataset and environment files are excluded from GitHub.*

## Application Workflow

The application follows this workflow:

1. The user enters purchase information through the Streamlit interface.
2. Python validates the input data.
3. The application calculates the purchase value using unit price and quantity.
4. The validated purchase record is inserted into PostgreSQL.
5. The record is identified as a new application entry (`UI_ENTRY`).
6. Customer profile metrics and RFM segments can be refreshed using the database function.
7. Power BI can be refreshed to load the latest database information.

## Database Design

The application uses two main tables:

### 1. amazon_purchases

Stores historical purchase records and new purchase entries.

Important columns include:

- `purchase_record_id`
- `Order Date`
- `Purchase Price Per Unit`
- `Quantity`
- `Shipping Address State`
- `Title`
- `ASIN/ISBN (Product Code)`
- `Category`
- `Survey ResponseID`
- `Purchase Value`
- `record_source`

The `record_source` column identifies whether a record comes from the historical dataset or the application.

### 2. customer_profiles

Stores customer-level purchase metrics and RFM analysis results.

Important metrics include:

- Total purchase records
- Total quantity
- Total purchase value
- Average purchase value
- Distinct purchase dates
- Recency
- Frequency
- Monetary
- RFM scores
- RFM customer segments

## RFM Analysis

The application calculates three important customer metrics:

- **Recency (R):** How recently a customer made a purchase.
- **Frequency (F):** Number of purchase records associated with a customer.
- **Monetary (M):** Total observed purchase value associated with a customer.

Based on these metrics, customers are assigned RFM scores and classified into three segments:

- Lower RFM
- Middle RFM
- Higher RFM

These segments help explore differences in observed customer purchase behaviour.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SadabAli/Customer-Behaviour-Purchase-Value-Repeat-Purchase-Analytics-Automation.git
```

Navigate to the project directory:

```bash
cd Customer-Behaviour-Purchase-Value-Repeat-Purchase-Analytics-Automation
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database Credentials

Create a `.env` file in the project root directory.

Add your database connection settings:

```env
DATABASE_URL="postgresql://USER:PASSWORD@HOST/DATABASE?sslmode=require"
```

Alternatively, configure the local PostgreSQL connection using the environment variables supported by `database/connection.py`.

**Important:** Never upload `.env` files or database credentials to GitHub.

### 5. Set Up the Database

Configure your PostgreSQL database and create the required tables using the project's database setup scripts.

For the cloud deployment, configure the Neon PostgreSQL connection and create the required database tables and functions.

### 6. Run the Application

```bash
streamlit run app.py
```

The Streamlit application should open in your browser.

## Power BI Integration

The PostgreSQL database can be connected to Power BI Desktop using the PostgreSQL database connector.

The main tables used for reporting are:

- `amazon_purchases`
- `customer_profiles`

The dashboard can be refreshed after new purchase records are inserted and customer profiles are updated.

**Note:** The current Power BI workflow uses Import mode, so the report needs to be refreshed to load the latest database data.

## Testing

The project includes tests for important application components, including:

- Data validation
- Data cleaning
- Purchase data processing
- Customer profile calculations

Run the test suite using:

```bash
pytest
```

## Project Links

- **GitHub Repository:** [Customer Behaviour, Purchase Value & Repeat-Purchase Analytics Automation](https://github.com/SadabAli/Customer-Behaviour-Purchase-Value-Repeat-Purchase-Analytics-Automation)
- **Live Streamlit Application:** Add your deployed application URL here.
- **Power BI Dashboard:** Add your dashboard link or screenshots here, if available.