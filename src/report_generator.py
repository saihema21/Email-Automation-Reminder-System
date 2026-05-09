import pandas as pd


def generate_report(report_data):

    report_df = pd.DataFrame(report_data)

    report_df.to_csv(
        "outputs/email_report.csv",
        index=False
    )

    print("Report Generated Successfully")