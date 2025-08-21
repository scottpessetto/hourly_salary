# Hourly Salary Calculator

A comprehensive tool for calculating salary earnings for workers on a 2-week on, 2-week off schedule with overtime rules.

## Work Schedule Details

- **Schedule**: 2 weeks on, 2 weeks off (14 working days per period)
- **Hours per day**: 12 hours
- **Overtime rules**:
  - Daily overtime: 1.5x pay for hours over 8 per day
  - Weekly overtime: 1.5x pay for hours over 40 per week
- **Total hours per work period**: 168 hours (14 days × 12 hours)

## Files

### 1. `salary_calculator.py`
Core calculation engine that handles:
- Daily pay calculations with overtime
- Weekly pay calculations with overtime
- Period-based salary calculations
- Rate schedule processing

**Usage:**
```bash
python salary_calculator.py
```

### 2. `scenario_comparison.py`
Comparison tool for analyzing different pay scenarios:
- Compare multiple rate schedules side by side
- Calculate earnings differences
- Show period-by-period breakdowns

**Usage:**
```bash
python scenario_comparison.py
```

### 3. `interactive_calculator.py`
User-friendly interactive interface with menu options:
1. Calculate salary for your original schedule
2. Compare example scenarios
3. Create and compare custom scenarios
4. Show overtime calculation breakdown
5. Exit

**Usage:**
```bash
python interactive_calculator.py
```

### 4. `streamlit_app.py` ⭐ **RECOMMENDED**
Modern web-based interface with editable tables for easy scenario comparison:
- Side-by-side editable tables for two scenarios
- Real-time calculations and comparisons
- Visual metrics and insights
- Quick example scenario loading
- Professional web interface

**Usage:**
```bash
streamlit run streamlit_app.py
```

## Key Insights from Analysis

Based on your original rate schedule, the analysis shows:

### Original Schedule Total Earnings: $674,955

### Scenario Comparisons:
- **Earlier Smaller Increases**: +1.10% more earnings ($7,424 additional)
- **Later Larger Increases**: -15.11% less earnings ($101,968 less)

### Key Takeaway:
**Getting pay raises earlier is significantly more valuable than getting larger raises later**, due to the compounding effect over time.

## Sample Calculation

For a $43/hour rate on a 12-hour day:
- Regular hours (8): 8 × $43 = $344
- Overtime hours (4): 4 × $43 × 1.5 = $258
- **Total daily pay: $602**

For a 7-day week (84 hours):
- Regular hours: 40 × $43 = $1,720
- Daily overtime: 28 × $43 × 1.5 = $1,806
- Weekly overtime: 16 × $43 × 1.5 = $1,032
- **Total weekly pay: $4,558**

For a 2-week period (168 hours):
- **Total period pay: $9,116**

## Requirements

- Python 3.6+
- pandas library
- streamlit library (for web app)

Install all requirements:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install pandas streamlit
```

## How to Use for Your Own Data

### Option 1: Web App (Recommended)
1. **Run the Streamlit app**: `streamlit run streamlit_app.py`
2. **Edit the tables** directly in your browser
3. **Click "Calculate & Compare"** to see results
4. **Use quick examples** to load pre-built scenarios

### Option 2: Command Line
1. **Run the interactive calculator**: `python interactive_calculator.py`
2. **Choose option 3** to create a custom scenario
3. **Enter your dates and rates** when prompted
4. **Compare** against the original schedule to see the difference

## Understanding the Output

The calculator shows:
- **Total earnings** for each time period
- **Work periods** (number of 2-week cycles)
- **Pay per work period** (earnings for each 2-week cycle)
- **Comparison percentages** between scenarios

This helps you make informed decisions about salary negotiations and timing of pay increases.
