
# CodeOrbit Tech – Task 1: Data Cleaning

## Data Analyst Internship – Batch 4

### Project Overview
This project focuses on cleaning and improving the quality of a raw sales dataset using Python and Pandas.

### Technologies Used
- Python
- Pandas
- NumPy
- VS Code

### Project Structure
```text
CodeOrbit_Task1_Data_Cleaning/
│
├── dataset/
│   └── raw_sales_data.csv
│
├── outputs/
│   ├── cleaned_sales_data.csv
│   └── cleaning_report.txt
│
├── task1_data_cleaning.py
└── README.md
```

### Data Cleaning Operations
1. Identified missing values.
2. Removed duplicate records.
3. Filled missing customer names and city values with "Unknown".
4. Replaced missing quantity and unit price using median values.
5. Removed unwanted spaces.
6. Standardized text formatting.
7. Exported the cleaned dataset.

### Final Results
- Original Records: 15
- Cleaned Records: 14
- Duplicate Records Removed: 1
- Remaining Missing Values: 0
- Remaining Duplicate Records: 0
- Total Columns: 7

### How to Run the Project

1. Install Python.
2. Install Pandas:
   `python -m pip install pandas`
3. Download or clone this repository.
4. Open the project folder in VS Code.
5. Run:

   `python task1_data_cleaning.py`

### Output Files
- `cleaned_sales_data.csv` – Final cleaned dataset.
- `cleaning_report.txt` – Data cleaning summary.

### Conclusion
The raw sales dataset was successfully cleaned using Python and Pandas. The final dataset is free from missing values and duplicate records and is ready for further analysis.

**Internship Organization:** CodeOrbit Tech  
**Internship:** Data Analyst Internship – Batch 4
