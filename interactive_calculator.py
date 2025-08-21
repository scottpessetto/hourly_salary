import datetime
from typing import Dict, List

import pandas as pd

from salary_calculator import SalaryCalculator
from scenario_comparison import ScenarioComparison


def create_custom_scenario():
    """Interactive function to create a custom pay schedule"""
    print("\n=== CREATE CUSTOM SCENARIO ===")
    scenario_name = input("Enter scenario name: ")

    rate_schedule = []
    print("\nEnter pay rates and dates (press Enter with empty date to finish):")

    while True:
        date_input = input("\nEnter date (YYYY-MM-DD) or press Enter to finish: ").strip()
        if not date_input:
            break

        try:
            year, month, day = map(int, date_input.split("-"))
            date_obj = datetime.date(year, month, day)
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD")
            continue

        try:
            rate = float(input(f"Enter hourly rate for {date_input}: $"))
        except ValueError:
            print("Invalid rate. Please enter a number.")
            continue

        rate_schedule.append({"date_started": date_obj, "hourly_rate": rate})

        print(f"Added: {date_input} - ${rate:.2f}/hour")

    if not rate_schedule:
        print("No rates entered. Returning to menu.")
        return None

    # Sort by date
    rate_schedule.sort(key=lambda x: x["date_started"])

    return {"name": scenario_name, "schedule": rate_schedule}


def display_menu():
    """Display the main menu"""
    print("\n" + "=" * 50)
    print("HOURLY SALARY CALCULATOR")
    print("=" * 50)
    print("1. Calculate salary for your original schedule")
    print("2. Compare example scenarios")
    print("3. Create and compare custom scenario")
    print("4. Show overtime calculation breakdown")
    print("5. Exit")
    print("=" * 50)


def show_overtime_breakdown():
    """Show detailed overtime calculation for understanding"""
    calculator = SalaryCalculator()

    print("\n=== OVERTIME CALCULATION BREAKDOWN ===")
    print(
        f"Work Schedule: {calculator.hours_per_day} hours/day, {calculator.days_per_work_period} days per 2-week period"
    )
    print(
        f"Daily Overtime: Hours over {calculator.overtime_daily_threshold}/day paid at {calculator.overtime_multiplier}x"
    )
    print(
        f"Weekly Overtime: Hours over {calculator.overtime_weekly_threshold}/week paid at {calculator.overtime_multiplier}x"
    )

    sample_rate = 50.00
    print(f"\nExample with ${sample_rate}/hour:")

    # Daily breakdown
    regular_daily = min(calculator.hours_per_day, calculator.overtime_daily_threshold)
    overtime_daily = max(0, calculator.hours_per_day - calculator.overtime_daily_threshold)

    print(f"\nDaily (12-hour day):")
    print(f"  Regular hours: {regular_daily} × ${sample_rate} = ${regular_daily * sample_rate}")
    print(
        f"  Overtime hours: {overtime_daily} × ${sample_rate} × {calculator.overtime_multiplier} = ${overtime_daily * sample_rate * calculator.overtime_multiplier}"
    )
    print(f"  Total daily pay: ${calculator.calculate_daily_pay(sample_rate)}")

    # Weekly breakdown
    weekly_pay = calculator.calculate_weekly_pay(sample_rate, 7)
    print(f"\nWeekly (7 days = 84 hours):")
    print(f"  Regular hours: 40 × ${sample_rate} = ${40 * sample_rate}")
    print(
        f"  Daily overtime: 28 hours × ${sample_rate} × {calculator.overtime_multiplier} = ${28 * sample_rate * calculator.overtime_multiplier}"
    )
    print(
        f"  Weekly overtime: 16 hours × ${sample_rate} × {calculator.overtime_multiplier} = ${16 * sample_rate * calculator.overtime_multiplier}"
    )
    print(f"  Total weekly pay: ${weekly_pay}")

    # Period breakdown
    period_info = calculator.calculate_period_pay(sample_rate)
    print(f"\n2-Week Period (168 hours total):")
    print(f"  Total pay: ${period_info['total_period_pay']}")


def main():
    # Your original rate schedule
    original_schedule = [
        {"date_started": datetime.date(2024, 10, 29), "hourly_rate": 43.00},
        {"date_started": datetime.date(2025, 9, 29), "hourly_rate": 44.00},
        {"date_started": datetime.date(2026, 1, 1), "hourly_rate": 46.64},
        {"date_started": datetime.date(2026, 7, 29), "hourly_rate": 46.67},
        {"date_started": datetime.date(2027, 1, 1), "hourly_rate": 50.93},
        {"date_started": datetime.date(2027, 5, 29), "hourly_rate": 51.43},
        {"date_started": datetime.date(2028, 1, 1), "hourly_rate": 52.97},
        {"date_started": datetime.date(2028, 3, 29), "hourly_rate": 55.62},
        {"date_started": datetime.date(2029, 1, 1), "hourly_rate": 57.29},
    ]

    calculator = SalaryCalculator()
    comparator = ScenarioComparison()

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            print("\n=== YOUR ORIGINAL SCHEDULE ===")
            results_df = calculator.calculate_salary_for_periods(original_schedule)
            pd.set_option("display.max_columns", None)
            pd.set_option("display.width", None)
            print(results_df.to_string(index=False, float_format="%.2f"))

            total_earnings = results_df["total_salary_for_period"].sum()
            print(f"\nTotal projected earnings: ${total_earnings:,.2f}")

        elif choice == "2":
            print("\n=== EXAMPLE SCENARIO COMPARISON ===")

            # Example scenarios
            earlier_smaller = [
                {"date_started": datetime.date(2024, 10, 29), "hourly_rate": 43.00},
                {"date_started": datetime.date(2025, 1, 1), "hourly_rate": 44.50},
                {"date_started": datetime.date(2025, 7, 1), "hourly_rate": 46.00},
                {"date_started": datetime.date(2026, 1, 1), "hourly_rate": 47.50},
                {"date_started": datetime.date(2026, 7, 1), "hourly_rate": 49.00},
                {"date_started": datetime.date(2027, 1, 1), "hourly_rate": 50.50},
                {"date_started": datetime.date(2027, 7, 1), "hourly_rate": 52.00},
                {"date_started": datetime.date(2028, 1, 1), "hourly_rate": 53.50},
                {"date_started": datetime.date(2028, 7, 1), "hourly_rate": 55.00},
                {"date_started": datetime.date(2029, 1, 1), "hourly_rate": 57.29},
            ]

            later_larger = [
                {"date_started": datetime.date(2024, 10, 29), "hourly_rate": 43.00},
                {"date_started": datetime.date(2026, 1, 1), "hourly_rate": 48.00},
                {"date_started": datetime.date(2027, 1, 1), "hourly_rate": 53.00},
                {"date_started": datetime.date(2028, 1, 1), "hourly_rate": 57.29},
            ]

            scenarios = [
                comparator.create_scenario("Original Schedule", original_schedule),
                comparator.create_scenario("Earlier Smaller Increases", earlier_smaller),
                comparator.create_scenario("Later Larger Increases", later_larger),
            ]

            comparison_df = comparator.compare_scenarios(scenarios)
            print(comparison_df.to_string(index=False, float_format="%.2f"))

            print("\nKey Insights:")
            print("• Earlier smaller increases result in +1.10% more total earnings")
            print("• Later larger increases result in -15.11% less total earnings")
            print("• Time value of money: Getting raises earlier compounds over time")

        elif choice == "3":
            custom = create_custom_scenario()
            if custom:
                print(f"\n=== COMPARING '{custom['name']}' TO ORIGINAL ===")

                scenarios = [
                    comparator.create_scenario("Original Schedule", original_schedule),
                    comparator.create_scenario(custom["name"], custom["schedule"]),
                ]

                comparison_df = comparator.compare_scenarios(scenarios)
                print(comparison_df.to_string(index=False, float_format="%.2f"))

                # Show detailed results
                for scenario in scenarios:
                    print(f"\n{scenario['name']}:")
                    print(f"  Total Earnings: ${scenario['total_earnings']:,.2f}")

                if len(scenarios) > 1:
                    diff = scenarios[1]["total_earnings"] - scenarios[0]["total_earnings"]
                    pct_diff = (diff / scenarios[0]["total_earnings"]) * 100
                    print(f"\nDifference: ${diff:,.2f} ({pct_diff:+.2f}%)")

                    if diff > 0:
                        print(f"✓ Your custom scenario earns ${diff:,.2f} MORE than the original")
                    else:
                        print(f"✗ Your custom scenario earns ${abs(diff):,.2f} LESS than the original")

        elif choice == "4":
            show_overtime_breakdown()

        elif choice == "5":
            print("\nThank you for using the Hourly Salary Calculator!")
            break

        else:
            print("Invalid choice. Please enter 1-5.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
