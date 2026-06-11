SELECT
    scheme_name,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV by Fund

SELECT
    amfi_code,
    AVG(nav) AS avg_nav
FROM fact_nav
GROUP BY amfi_code;

--------------------------------------------------

-- 3. Monthly Average NAV

SELECT
    strftime('%Y-%m', date) AS month,
    AVG(nav) AS avg_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

--------------------------------------------------

-- 4. Total Transactions by Type

SELECT
    transaction_type,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY transaction_type;

--------------------------------------------------

-- 5. Total Investment Amount by State

SELECT
    state,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

--------------------------------------------------

-- 6. Funds with Expense Ratio Below 1%

SELECT
    scheme_name,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

--------------------------------------------------

-- 7. Average Return by Category

SELECT
    category,
    AVG(return_3yr_pct) AS avg_return_3yr
FROM fact_performance
GROUP BY category;

--------------------------------------------------

-- 8. Top 10 Investors by Investment Amount

SELECT
    investor_id,
    SUM(amount_inr) AS total_investment
FROM fact_transactions
GROUP BY investor_id
ORDER BY total_investment DESC
LIMIT 10;

--------------------------------------------------

-- 9. Transactions by KYC Status

SELECT
    kyc_status,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY kyc_status;

--------------------------------------------------

-- 10. Average Sharpe Ratio

SELECT
    AVG(sharpe_ratio) AS avg_sharpe_ratio
FROM fact_performance;