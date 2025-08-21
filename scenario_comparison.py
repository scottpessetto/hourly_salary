import datetime
from typing import Dict, List

import pandas as pd

from salary_calculator import SalaryCalculator


class ScenarioComparison:
    def __init__(self):
        self.calculator = SalaryCalculator()

    def create_scenario(self, name: str, rate_schedule: List[Dict]) -> Dict:
        """Create a scenario with a name and rate schedule"""
        results_df = self.calculator.calculate_salary_for_periods(rate_schedule)
        total_earnings = results_df["total_salary_for_period"].sum()

        return {"name": name, "rate_schedule": rate_schedule, "results": results_df, "total_earnings": total_earnings}

    def compare_scenarios(self, scenarios: List[Dict]) -> pd.DataFrame:
        """Compare multiple scenarios side by side"""
        comparison_data = []

        for scenario in scenarios:
            comparison_data.append(
                {
                    "scenario_name": scenario["name"],
                    "total_earnings": scenario["total_earnings"],
                    "num_rate_changes": len(scenario["rate_schedule"]),
                    "starting_rate": scenario["rate_schedule"][0]["hourly_rate"],
                    "ending_rate": scenario["rate_schedule"][-1]["hourly_rate"],
                    "total_rate_increase": scenario["rate_schedule"][-1]["hourly_rate"]
                    - scenario["rate_schedule"][0]["hourly_rate"],
                }
            )

        comparison_df = pd.DataFrame(comparison_data)

        # Calculate differences from base scenario (first one)
        if len(comparison_df) > 1:
            base_earnings = comparison_df.iloc[0]["total_earnings"]
            comparison_df["earnings_difference"] = comparison_df["total_earnings"] - base_earnings
            comparison_df["earnings_difference_pct"] = (comparison_df["earnings_difference"] / base_earnings) * 100

        return comparison_df

    def detailed_period_comparison(self, scenarios: List[Dict]) -> pd.DataFrame:
        """Show detailed period-by-period comparison"""
        all_periods = []

        for scenario in scenarios:
            for _, row in scenario["results"].iterrows():
                all_periods.append(
                    {
                        "scenario": scenario["name"],
                        "date_started": row["date_started"],
                        "hourly_rate": row["hourly_rate"],
                        "work_periods": row["work_periods"],
                        "pay_per_period": row["pay_per_work_period"],
                        "total_salary_for_period": row["total_salary_for_period"],
                    }
                )

        return pd.DataFrame(all_periods)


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

    # Example alternative scenario: Earlier but smaller increases
    earlier_smaller_increases = [
        {"date_started": datetime.date(2024, 10, 29), "hourly_rate": 43.00},
        {"date_started": datetime.date(2025, 1, 1), "hourly_rate": 44.50},  # Earlier, smaller increase
        {"date_started": datetime.date(2025, 7, 1), "hourly_rate": 46.00},  # Earlier, smaller increase
        {"date_started": datetime.date(2026, 1, 1), "hourly_rate": 47.50},  # Earlier, smaller increase
        {"date_started": datetime.date(2026, 7, 1), "hourly_rate": 49.00},  # Earlier, smaller increase
        {"date_started": datetime.date(2027, 1, 1), "hourly_rate": 50.50},  # Earlier, smaller increase
        {"date_started": datetime.date(2027, 7, 1), "hourly_rate": 52.00},  # Earlier, smaller increase
        {"date_started": datetime.date(2028, 1, 1), "hourly_rate": 53.50},  # Earlier, smaller increase
        {"date_started": datetime.date(2028, 7, 1), "hourly_rate": 55.00},  # Earlier, smaller increase
        {"date_started": datetime.date(2029, 1, 1), "hourly_rate": 57.29},  # Same final rate
    ]

    # Example alternative scenario: Later but larger increases
    later_larger_increases = [
        {"date_started": datetime.date(2024, 10, 29), "hourly_rate": 43.00},
        {"date_started": datetime.date(2026, 1, 1), "hourly_rate": 48.00},  # Later, larger jump
        {"date_started": datetime.date(2027, 1, 1), "hourly_rate": 53.00},  # Later, larger jump
        {"date_started": datetime.date(2028, 1, 1), "hourly_rate": 57.29},  # Later, larger jump to final
    ]

    comparator = ScenarioComparison()

    # Create scenarios
    scenarios = [
        comparator.create_scenario("Original Schedule", original_schedule),
        comparator.create_scenario("Earlier Smaller Increases", earlier_smaller_increases),
        comparator.create_scenario("Later Larger Increases", later_larger_increases),
    ]

    print("=== SCENARIO COMPARISON ===")
    comparison_df = comparator.compare_scenarios(scenarios)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    print(comparison_df.to_string(index=False, float_format="%.2f"))

    print("\n=== DETAILED ANALYSIS ===")
    for i, scenario in enumerate(scenarios):
        print(f"\n{scenario['name']}:")
        print(f"  Total Earnings: ${scenario['total_earnings']:,.2f}")
        if i > 0:
            diff = scenario["total_earnings"] - scenarios[0]["total_earnings"]
            pct_diff = (diff / scenarios[0]["total_earnings"]) * 100
            print(f"  Difference from Original: ${diff:,.2f} ({pct_diff:+.2f}%)")

    print("\n=== PERIOD-BY-PERIOD COMPARISON ===")
    detailed_df = comparator.detailed_period_comparison(scenarios)

    # Pivot to show scenarios side by side
    pivot_df = detailed_df.pivot_table(
        index=["date_started", "work_periods"],
        columns="scenario",
        values=["hourly_rate", "total_salary_for_period"],
        aggfunc="first",
    )

    print(pivot_df.to_string(float_format="%.2f"))

    return scenarios, comparison_df


if __name__ == "__main__":
    scenarios, comparison = main()
