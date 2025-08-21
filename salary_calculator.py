import datetime
from typing import Dict, List, Tuple

import pandas as pd


class SalaryCalculator:
    def __init__(self):
        self.hours_per_day = 12
        self.days_per_work_period = 14
        self.overtime_daily_threshold = 8
        self.overtime_weekly_threshold = 40
        self.overtime_multiplier = 1.5

    def calculate_daily_pay(self, hourly_rate: float) -> float:
        """Calculate pay for a single 12-hour day"""
        regular_hours = min(self.hours_per_day, self.overtime_daily_threshold)
        overtime_hours = max(0, self.hours_per_day - self.overtime_daily_threshold)

        regular_pay = regular_hours * hourly_rate
        overtime_pay = overtime_hours * hourly_rate * self.overtime_multiplier

        return regular_pay + overtime_pay

    def calculate_weekly_pay(self, hourly_rate: float, days_worked: int) -> float:
        """Calculate pay for a week with additional weekly overtime rules"""
        total_hours = days_worked * self.hours_per_day

        # Calculate daily overtime first
        daily_regular_hours = min(self.hours_per_day, self.overtime_daily_threshold) * days_worked
        daily_overtime_hours = max(0, self.hours_per_day - self.overtime_daily_threshold) * days_worked

        # Calculate weekly overtime (hours over 40 that aren't already counted as daily overtime)
        if total_hours > self.overtime_weekly_threshold:
            # Hours that are regular time but exceed weekly threshold
            weekly_regular_hours = daily_regular_hours
            if weekly_regular_hours > self.overtime_weekly_threshold:
                additional_weekly_overtime = weekly_regular_hours - self.overtime_weekly_threshold
                weekly_regular_hours = self.overtime_weekly_threshold
                daily_overtime_hours += additional_weekly_overtime
            else:
                weekly_regular_hours = daily_regular_hours
        else:
            weekly_regular_hours = daily_regular_hours

        regular_pay = weekly_regular_hours * hourly_rate
        overtime_pay = daily_overtime_hours * hourly_rate * self.overtime_multiplier

        return regular_pay + overtime_pay

    def calculate_period_pay(self, hourly_rate: float) -> Dict[str, float]:
        """Calculate pay for a 2-week work period (14 days)"""
        # Week 1: 7 days
        week1_pay = self.calculate_weekly_pay(hourly_rate, 7)

        # Week 2: 7 days
        week2_pay = self.calculate_weekly_pay(hourly_rate, 7)

        total_pay = week1_pay + week2_pay

        return {
            "week1_pay": week1_pay,
            "week2_pay": week2_pay,
            "total_period_pay": total_pay,
            "total_hours": self.days_per_work_period * self.hours_per_day,
            "regular_hours_per_week": min(7 * self.hours_per_day, self.overtime_weekly_threshold),
            "overtime_hours_per_week": max(0, 7 * self.hours_per_day - self.overtime_weekly_threshold),
        }

    def calculate_partial_period_pay(self, hourly_rate: float, days_worked: int) -> float:
        """Calculate pay for a partial work period (less than 14 days)"""
        if days_worked <= 0:
            return 0.0

        # Calculate pay for the actual days worked
        # Split into weeks for proper overtime calculation
        full_weeks = days_worked // 7
        remaining_days = days_worked % 7

        total_pay = 0.0

        # Calculate pay for full weeks
        for _ in range(full_weeks):
            total_pay += self.calculate_weekly_pay(hourly_rate, 7)

        # Calculate pay for remaining days
        if remaining_days > 0:
            total_pay += self.calculate_weekly_pay(hourly_rate, remaining_days)

        return total_pay

    def calculate_salary_for_periods(self, rate_schedule: List[Dict]) -> pd.DataFrame:
        """Calculate salary for each period in the rate schedule"""
        results = []

        for i, period in enumerate(rate_schedule):
            date_started = period["date_started"]
            hourly_rate = period["hourly_rate"]

            # Calculate next period start date (or use a default end date for the last period)
            if i < len(rate_schedule) - 1:
                next_date = rate_schedule[i + 1]["date_started"]
            else:
                # For the last period, calculate for one year
                next_date = date_started + datetime.timedelta(days=365)

            # Calculate number of work periods between dates
            days_between = (next_date - date_started).days

            # Calculate work periods accounting for 2-week on, 2-week off cycle
            # Each cycle is 28 days (14 work + 14 off)
            full_cycles = days_between // 28
            remaining_days = days_between % 28

            # Calculate pay for full cycles
            period_pay_info = self.calculate_period_pay(hourly_rate)
            full_cycles_pay = period_pay_info["total_period_pay"] * full_cycles

            # Calculate pay for partial cycle
            # If remaining days > 14, it includes a full work period + some off time
            # If remaining days <= 14, it's a partial work period
            partial_pay = 0.0
            partial_work_days = 0

            if remaining_days > 14:
                # Full work period (14 days) + partial off time
                partial_pay = period_pay_info["total_period_pay"]
                partial_work_days = 14
            elif remaining_days > 0:
                # Partial work period
                partial_work_days = remaining_days
                partial_pay = self.calculate_partial_period_pay(hourly_rate, remaining_days)

            total_salary = full_cycles_pay + partial_pay
            total_work_periods = full_cycles + (partial_work_days / 14 if partial_work_days > 0 else 0)

            results.append(
                {
                    "date_started": date_started,
                    "hourly_rate": hourly_rate,
                    "days_in_period": days_between,
                    "full_work_periods": full_cycles,
                    "partial_work_days": partial_work_days,
                    "total_work_periods": total_work_periods,
                    "pay_per_work_period": period_pay_info["total_period_pay"],
                    "total_salary_for_period": total_salary,
                    "weekly_pay": period_pay_info["week1_pay"],
                    "hours_per_work_period": period_pay_info["total_hours"],
                }
            )

        return pd.DataFrame(results)


def main():
    # Your provided rate schedule
    rate_data = [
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

    print("=== WORK SCHEDULE ANALYSIS ===")
    print(f"Hours per day: {calculator.hours_per_day}")
    print(f"Days per work period: {calculator.days_per_work_period}")
    print(f"Schedule: 2 weeks on, 2 weeks off")
    overtime_msg = (
        f"Overtime: 1.5x for hours over {calculator.overtime_daily_threshold}/day "
        f"and over {calculator.overtime_weekly_threshold}/week"
    )
    print(overtime_msg)
    print()

    # Show detailed breakdown for one period
    sample_rate = 43.00
    period_breakdown = calculator.calculate_period_pay(sample_rate)
    print(f"=== SAMPLE CALCULATION (${sample_rate}/hour) ===")
    print(f"Week 1 pay: ${period_breakdown['week1_pay']:,.2f}")
    print(f"Week 2 pay: ${period_breakdown['week2_pay']:,.2f}")
    print(f"Total 2-week period pay: ${period_breakdown['total_period_pay']:,.2f}")
    print(f"Total hours in period: {period_breakdown['total_hours']}")
    print()

    # Calculate for all periods
    results_df = calculator.calculate_salary_for_periods(rate_data)

    print("=== SALARY CALCULATIONS BY PERIOD ===")
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    print(results_df.to_string(index=False, float_format="%.2f"))

    print("\n=== SUMMARY ===")
    total_earnings = results_df["total_salary_for_period"].sum()
    print(f"Total projected earnings across all periods: ${total_earnings:,.2f}")

    return results_df


if __name__ == "__main__":
    results = main()
