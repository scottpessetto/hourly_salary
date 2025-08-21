import datetime

import pandas as pd
import streamlit as st

from salary_calculator import SalaryCalculator
from scenario_comparison import ScenarioComparison

# Configure page
st.set_page_config(page_title="Hourly Salary Calculator", page_icon="💰", layout="wide")


def create_default_schedule():
    """Create the default schedule from your original data"""
    return pd.DataFrame(
        [
            {"Date Started": datetime.date(2024, 10, 29), "Hourly Rate": 43.00},
            {"Date Started": datetime.date(2025, 9, 29), "Hourly Rate": 44.00},
            {"Date Started": datetime.date(2026, 1, 1), "Hourly Rate": 46.64},
            {"Date Started": datetime.date(2026, 7, 29), "Hourly Rate": 46.67},
            {"Date Started": datetime.date(2027, 1, 1), "Hourly Rate": 50.93},
            {"Date Started": datetime.date(2027, 5, 29), "Hourly Rate": 51.43},
            {"Date Started": datetime.date(2028, 1, 1), "Hourly Rate": 52.97},
            {"Date Started": datetime.date(2028, 3, 29), "Hourly Rate": 55.62},
            {"Date Started": datetime.date(2029, 1, 1), "Hourly Rate": 57.29},
        ]
    )


def convert_df_to_schedule(df):
    """Convert DataFrame to the format expected by the calculator"""
    # Sort by date to ensure proper chronological order
    df_sorted = df.sort_values("Date Started").reset_index(drop=True)
    schedule = []
    for _, row in df_sorted.iterrows():
        schedule.append({"date_started": row["Date Started"], "hourly_rate": row["Hourly Rate"]})
    return schedule


def main():
    st.title("💰 Hourly Salary Calculator")
    st.markdown("**2-week on, 2-week off schedule with overtime calculations**")

    # Sidebar with work schedule info
    with st.sidebar:
        st.header("Work Schedule Details")
        st.write("• **Schedule**: 2 weeks on, 2 weeks off")
        st.write("• **Hours per day**: 12 hours")
        st.write("• **Days per period**: 14 days")
        st.write("• **Total hours per period**: 168 hours")
        st.write("")
        st.write("**Overtime Rules:**")
        st.write("• Daily OT: 1.5x for hours over 8/day")
        st.write("• Weekly OT: 1.5x for hours over 40/week")

    # Initialize session state
    if "scenario1_df" not in st.session_state:
        st.session_state.scenario1_df = create_default_schedule()
    if "scenario2_df" not in st.session_state:
        st.session_state.scenario2_df = create_default_schedule()

    # Create two columns for side-by-side comparison
    col1, col2 = st.columns(2)

    with col1:
        st.header("📊 Scenario 1")
        scenario1_name = st.text_input("Scenario 1 Name", value="Original Schedule", key="s1_name")

        st.subheader("Pay Schedule")

        # Add/Remove rows buttons
        col1a, col1b = st.columns(2)
        with col1a:
            if st.button("➕ Add Row", key="add1"):
                new_row = pd.DataFrame([{"Date Started": datetime.date.today(), "Hourly Rate": 50.00}])
                st.session_state.scenario1_df = pd.concat([st.session_state.scenario1_df, new_row], ignore_index=True)
        with col1b:
            if st.button("➖ Remove Last Row", key="remove1") and len(st.session_state.scenario1_df) > 1:
                st.session_state.scenario1_df = st.session_state.scenario1_df.iloc[:-1]

        # Editable table for scenario 1
        scenario1_edited = st.data_editor(
            st.session_state.scenario1_df,
            column_config={
                "Date Started": st.column_config.DateColumn(
                    "Date Started", help="Date when this hourly rate starts", format="YYYY-MM-DD"
                ),
                "Hourly Rate": st.column_config.NumberColumn(
                    "Hourly Rate ($)",
                    help="Hourly rate in dollars",
                    min_value=0.0,
                    max_value=200.0,
                    step=0.01,
                    format="$%.2f",
                ),
            },
            num_rows="dynamic",
            key="scenario1_editor",
        )
        # Update session state with edited data
        st.session_state.scenario1_df = scenario1_edited

    with col2:
        st.header("📊 Scenario 2")
        scenario2_name = st.text_input("Scenario 2 Name", value="Alternative Schedule", key="s2_name")

        st.subheader("Pay Schedule")

        # Add/Remove rows buttons
        col2a, col2b = st.columns(2)
        with col2a:
            if st.button("➕ Add Row", key="add2"):
                new_row = pd.DataFrame([{"Date Started": datetime.date.today(), "Hourly Rate": 50.00}])
                st.session_state.scenario2_df = pd.concat([st.session_state.scenario2_df, new_row], ignore_index=True)
        with col2b:
            if st.button("➖ Remove Last Row", key="remove2") and len(st.session_state.scenario2_df) > 1:
                st.session_state.scenario2_df = st.session_state.scenario2_df.iloc[:-1]

        # Editable table for scenario 2
        st.session_state.scenario2_df = st.data_editor(
            st.session_state.scenario2_df,
            column_config={
                "Date Started": st.column_config.DateColumn(
                    "Date Started", help="Date when this hourly rate starts", format="YYYY-MM-DD"
                ),
                "Hourly Rate": st.column_config.NumberColumn(
                    "Hourly Rate ($)",
                    help="Hourly rate in dollars",
                    min_value=0.0,
                    max_value=200.0,
                    step=0.01,
                    format="$%.2f",
                ),
            },
            num_rows="dynamic",
            key="scenario2_data_editor",
            use_container_width=True,
        )

    # Calculate button
    if st.button("🔄 Calculate & Compare", type="primary"):
        try:
            # Convert DataFrames to calculator format
            schedule1 = convert_df_to_schedule(st.session_state.scenario1_df)
            schedule2 = convert_df_to_schedule(st.session_state.scenario2_df)

            # Create calculator and comparator
            comparator = ScenarioComparison()

            # Create scenarios
            scenarios = [
                comparator.create_scenario(scenario1_name, schedule1),
                comparator.create_scenario(scenario2_name, schedule2),
            ]

            # Display comparison summary
            st.header("📈 Comparison Results")

            # Summary metrics
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(label=f"{scenario1_name} Total", value=f"${scenarios[0]['total_earnings']:,.0f}")

            with col2:
                st.metric(label=f"{scenario2_name} Total", value=f"${scenarios[1]['total_earnings']:,.0f}")

            with col3:
                diff = scenarios[1]["total_earnings"] - scenarios[0]["total_earnings"]
                pct_diff = (diff / scenarios[0]["total_earnings"]) * 100
                st.metric(label="Difference", value=f"${diff:,.0f}", delta=f"{pct_diff:+.2f}%")

            # Detailed comparison table
            comparison_df = comparator.compare_scenarios(scenarios)

            st.subheader("📋 Detailed Comparison")
            st.dataframe(
                comparison_df.style.format(
                    {
                        "total_earnings": "${:,.0f}",
                        "starting_rate": "${:.2f}",
                        "ending_rate": "${:.2f}",
                        "total_rate_increase": "${:.2f}",
                        "earnings_difference": "${:,.0f}",
                        "earnings_difference_pct": "{:+.2f}%",
                    }
                ),
                use_container_width=True,
            )

            # Period-by-period breakdown
            st.subheader("📅 Period-by-Period Breakdown")

            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**{scenario1_name}**")
                results1 = scenarios[0]["results"][
                    [
                        "date_started",
                        "hourly_rate",
                        "total_work_periods",
                        "partial_work_days",
                        "total_salary_for_period",
                    ]
                ].copy()
                results1.columns = ["Date Started", "Hourly Rate", "Work Periods", "Partial Days", "Total Salary"]
                st.dataframe(
                    results1.style.format(
                        {"Hourly Rate": "${:.2f}", "Work Periods": "{:.2f}", "Total Salary": "${:,.0f}"}
                    ),
                    use_container_width=True,
                )

            with col2:
                st.write(f"**{scenario2_name}**")
                results2 = scenarios[1]["results"][
                    [
                        "date_started",
                        "hourly_rate",
                        "total_work_periods",
                        "partial_work_days",
                        "total_salary_for_period",
                    ]
                ].copy()
                results2.columns = ["Date Started", "Hourly Rate", "Work Periods", "Partial Days", "Total Salary"]
                st.dataframe(
                    results2.style.format(
                        {"Hourly Rate": "${:.2f}", "Work Periods": "{:.2f}", "Total Salary": "${:,.0f}"}
                    ),
                    use_container_width=True,
                )

            # Key insights
            st.subheader("💡 Key Insights")
            if diff > 0:
                st.success(f"✅ {scenario2_name} earns **${diff:,.0f} more** ({pct_diff:+.2f}%) than {scenario1_name}")
            elif diff < 0:
                st.error(
                    f"❌ {scenario2_name} earns **${abs(diff):,.0f} less** ({pct_diff:.2f}%) than {scenario1_name}"
                )
            else:
                st.info("🟰 Both scenarios result in the same total earnings")

            st.info(
                "💡 **Remember**: Getting pay raises earlier is typically more valuable due to the compounding effect over time!"
            )

        except Exception as e:
            st.error(f"Error in calculation: {str(e)}")
            st.error("Please check your data and try again.")

    # Quick examples section
    with st.expander("📚 Quick Examples"):
        st.write("**Example Scenarios to Try:**")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Load: Earlier Smaller Increases"):
                st.session_state.scenario2_df = pd.DataFrame(
                    [
                        {"Date Started": datetime.date(2024, 10, 29), "Hourly Rate": 43.00},
                        {"Date Started": datetime.date(2025, 1, 1), "Hourly Rate": 44.50},
                        {"Date Started": datetime.date(2025, 7, 1), "Hourly Rate": 46.00},
                        {"Date Started": datetime.date(2026, 1, 1), "Hourly Rate": 47.50},
                        {"Date Started": datetime.date(2026, 7, 1), "Hourly Rate": 49.00},
                        {"Date Started": datetime.date(2027, 1, 1), "Hourly Rate": 50.50},
                        {"Date Started": datetime.date(2027, 7, 1), "Hourly Rate": 52.00},
                        {"Date Started": datetime.date(2028, 1, 1), "Hourly Rate": 53.50},
                        {"Date Started": datetime.date(2028, 7, 1), "Hourly Rate": 55.00},
                        {"Date Started": datetime.date(2029, 1, 1), "Hourly Rate": 57.29},
                    ]
                )
                st.rerun()

        with col2:
            if st.button("Load: Later Larger Increases"):
                st.session_state.scenario2_df = pd.DataFrame(
                    [
                        {"Date Started": datetime.date(2024, 10, 29), "Hourly Rate": 43.00},
                        {"Date Started": datetime.date(2026, 1, 1), "Hourly Rate": 48.00},
                        {"Date Started": datetime.date(2027, 1, 1), "Hourly Rate": 53.00},
                        {"Date Started": datetime.date(2028, 1, 1), "Hourly Rate": 57.29},
                    ]
                )
                st.rerun()


if __name__ == "__main__":
    main()
