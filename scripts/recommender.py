import pandas as pd

fund_metrics = pd.read_csv(
    '../data/processed/scheme_performance_cleaned.csv'
)

print(fund_metrics.head())


def recommend_funds(risk_appetite):

    recommendations = (
        fund_metrics[
            fund_metrics['risk_grade'] == risk_appetite
        ]
        .sort_values(
            'sharpe_ratio',
            ascending=False
        )
        [['scheme_name',
          'category',
          'sharpe_ratio',
          'risk_grade']]
        .head(3)
    )

    return recommendations

print(recommend_funds('Moderate'))