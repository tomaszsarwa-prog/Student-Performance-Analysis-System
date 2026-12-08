# Student Performance Analysis System

## Project Overview

The Student Performance Analysis System is a Python-based
academic project developed for the Creative Computing and AI
programme at SAE Institute London.

The application processes student records, calculates academic
results, stores data in CSV format and provides statistical
analysis and graphical visualisations.

## Key Features

- Management of 20 fictional student records
- Analysis of five academic subjects
- Automatic calculation of total and average marks
- Identification of highest and lowest marks
- Grade classification and Pass/Fail decisions
- CSV data storage and retrieval
- Data validation and exception handling
- Statistical analysis using NumPy and Pandas
- Five data visualisations using Matplotlib
- Modular Python application architecture

## Technologies Used

- Python 3.13
- Visual Studio Code
- NumPy
- Pandas
- Matplotlib
- CSV
- GitHub

## Project Structure

| File or Folder | Description |
|---|---|
| main.py | Main application |
| college.py | College information |
| student.py | Student records |
| marks.py | Subject marks |
| result.py | Academic calculations |
| storage.py | CSV storage and retrieval |
| analysis.py | Statistical analysis and visualisations |
| students.csv | Student dataset |
| requirements.txt | Required Python libraries |
| Charts/ | Generated data visualisations |
| Screenshots/ | Development and testing evidence |
| Documentation/ | Project documentation directory |

## Installation and Usage

Download or clone this repository and open the project
folder in Visual Studio Code.

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

Run the main application:

```bash
python main.py
```

Run the data analysis module:

```bash
python analysis.py
```

Close each Matplotlib chart window to display the next chart.

The main application generates or updates students.csv.

## Data Analysis and Results

The dataset contains 20 fictional students, five subjects
and 100 individual subject marks.

| Metric | Result |
|---|---:|
| Total students | 20 |
| Students passed | 16 |
| Students failed | 4 |
| Pass rate | 80% |
| Fail rate | 20% |
| Overall average | 68.04% |
| Median | 73.20% |
| Highest student average | 93.80% |
| Lowest student average | 33.00% |
| Standard deviation | 18.27 |

## Subject Performance

| Subject | Average Mark |
|---|---:|
| Python Programming | 66.35% |
| Web Design | 68.85% |
| Artificial Intelligence | 69.00% |
| Creative Tools | 71.80% |
| Mathematics | 64.20% |

## Data Visualisations

### 1. Pass and Fail Distribution

![Pass and Fail](Charts/chart_01_pass_fail.png)

### 2. Subject Averages

![Subject Averages](Charts/chart_02_subject_averages.png)

### 3. Individual Student Performance

![Student Performance](Charts/chart_03_student_performance.png)

### 4. Marks Distribution

![Marks Distribution](Charts/chart_04_marks_distribution.png)

### 5. Student Performance Heatmap

![Performance Heatmap](Charts/chart_05_performance_heatmap.png)

## Testing and Validation

Manual testing was conducted during application development,
including:

- Valid student records
- Invalid numerical values
- Negative marks
- Marks exceeding 100
- Missing marks
- Missing CSV files
- Empty CSV files
- CSV saving and retrieval
- Statistical calculations
- Matplotlib chart generation

Development and testing evidence is available in the
[Screenshots](Screenshots/) directory.

## Project Documentation

The project documentation consists of:

1. Production Documentation
2. Data Analysis and Findings
3. Testing and Validation
4. Final Project Evaluation
5. User Guide

[Documentation directory](Documentation/)

## Limitations and Future Development

The current application uses a command-line interface
and a fictional academic dataset.

Potential future improvements include:

- Graphical user interface
- Database integration
- Interactive student record management
- Automated testing
- Additional statistical analysis
- API integration where appropriate

The grading rules are defined for this educational prototype
and do not represent official SAE grading regulations.

## Author

**Tomasz Sarwa**

Creative Computing and AI

SAE Institute London

Academic Year 2026/2027

## Academic Purpose

This project was developed for educational purposes.
All student records and academic results used in the
application are fictional.
