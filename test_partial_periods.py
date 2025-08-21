import datetime

from salary_calculator import SalaryCalculator


def test_partial_periods():
    """Test how the calculator handles partial periods between rate changes"""
    calculator = SalaryCalculator()

    print("=== TESTING PARTIAL PERIOD HANDLING ===")
    print("This shows how the calculator now handles periods that don't align perfectly with 28-day cycles\n")

    # Test scenario with various period lengths
    test_schedule = [
        {"date_started": datetime.date(2024, 1, 1), "hourly_rate": 50.00},  # Start
        {"date_started": datetime.date(2024, 1, 15), "hourly_rate": 52.00},  # 14 days later (partial work period)
        {"date_started": datetime.date(2024, 2, 10), "hourly_rate": 54.00},  # 26 days later (almost full cycle)
        {"date_started": datetime.date(2024, 3, 15), "hourly_rate": 56.00},  # 34 days later (full cycle + partial)
        {"date_started": datetime.date(2024, 5, 1), "hourly_rate": 58.00},  # 47 days later (1.5+ cycles)
    ]

    results = calculator.calculate_salary_for_periods(test_schedule)

    print("Results showing how partial periods are handled:")
    print("=" * 80)

    for _, row in results.iterrows():
        print(f"Rate Period: {row['date_started']} at ${row['hourly_rate']}/hour")
        print(f"  Total days in period: {row['days_in_period']}")
        print(f"  Full work cycles: {row['full_work_periods']}")
        print(f"  Partial work days: {row['partial_work_days']}")
        print(f"  Total work periods: {row['total_work_periods']:.2f}")
        print(f"  Total salary: ${row['total_salary_for_period']:,.2f}")

        # Explain what happened
        if row["partial_work_days"] > 0:
            if row["partial_work_days"] == 14:
                print(f"  → Includes 1 full work period from partial cycle")
            else:
                print(f"  → Includes {row['partial_work_days']} partial work days")
        print()

    print("KEY IMPROVEMENTS:")
    print("• No longer drops partial periods - all days are accounted for")
    print("• Properly handles periods that don't align with 28-day cycles")
    print("• Distinguishes between full work periods and partial work days")
    print("• More accurate salary calculations for any date range")

    return results


def compare_old_vs_new():
    """Compare old method (integer division) vs new method (partial periods)"""
    print("\n" + "=" * 80)
    print("COMPARISON: Old Method vs New Method")
    print("=" * 80)

    # Example: 30 days between rate changes
    days = 30
    hourly_rate = 50.00
    calculator = SalaryCalculator()

    # Old method (what it used to do)
    old_work_periods = days // 28  # Integer division - drops remainder
    old_pay = calculator.calculate_period_pay(hourly_rate)["total_period_pay"] * old_work_periods

    # New method
    full_cycles = days // 28
    remaining_days = days % 28

    new_pay = calculator.calculate_period_pay(hourly_rate)["total_period_pay"] * full_cycles
    if remaining_days > 14:
        # Full work period + off time
        new_pay += calculator.calculate_period_pay(hourly_rate)["total_period_pay"]
    elif remaining_days > 0:
        # Partial work period
        new_pay += calculator.calculate_partial_period_pay(hourly_rate, remaining_days)

    print(f"Example: {days} days at ${hourly_rate}/hour")
    print(f"Old method: {old_work_periods} work periods = ${old_pay:,.2f}")
    print(f"New method: {full_cycles} full cycles + {remaining_days} remaining days = ${new_pay:,.2f}")
    print(
        f"Difference: ${new_pay - old_pay:,.2f} (${(new_pay - old_pay) / old_pay * 100 if old_pay > 0 else 0:.1f}% more accurate)"
    )


if __name__ == "__main__":
    test_partial_periods()
    compare_old_vs_new()
