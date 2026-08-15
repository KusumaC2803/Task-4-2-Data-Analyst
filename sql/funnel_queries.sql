-- Task 4: Application Funnel Analysis

-- 1. Overall funnel
SELECT
    SUM(Applications_Submitted) AS applications_submitted,
    SUM(First_Round_Interviews) AS first_round_interviews,
    SUM(Second_Round_Interviews) AS second_round_interviews,
    SUM(Offer_Received) AS offers
FROM applications;


-- 2. Funnel conversion
WITH funnel AS (
    SELECT
        SUM(Applications_Submitted) AS applications_submitted,
        SUM(First_Round_Interviews) AS first_round_interviews,
        SUM(Second_Round_Interviews) AS second_round_interviews,
        SUM(Offer_Received) AS offers
    FROM applications
)

SELECT
    applications_submitted,
    first_round_interviews,
    second_round_interviews,
    offers,

    ROUND(
        100.0 * first_round_interviews /
        NULLIF(applications_submitted, 0), 2
    ) AS application_to_first_round_pct,

    ROUND(
        100.0 * second_round_interviews /
        NULLIF(first_round_interviews, 0), 2
    ) AS first_to_second_round_pct,

    ROUND(
        100.0 * offers /
        NULLIF(second_round_interviews, 0), 2
    ) AS second_round_to_offer_pct,

    ROUND(
        100.0 * offers /
        NULLIF(applications_submitted, 0), 2
    ) AS overall_offer_conversion_pct

FROM funnel;


-- 3. Funnel by search platform
SELECT
    Primary_Search_Platform,
    SUM(Applications_Submitted) AS applications_submitted,
    SUM(First_Round_Interviews) AS first_round_interviews,
    SUM(Second_Round_Interviews) AS second_round_interviews,
    SUM(Offer_Received) AS offers
FROM applications
GROUP BY Primary_Search_Platform
ORDER BY applications_submitted DESC;


-- 4. Funnel by region
SELECT
    Region,
    SUM(Applications_Submitted) AS applications_submitted,
    SUM(First_Round_Interviews) AS first_round_interviews,
    SUM(Second_Round_Interviews) AS second_round_interviews,
    SUM(Offer_Received) AS offers
FROM applications
GROUP BY Region
ORDER BY applications_submitted DESC;


-- 5. Funnel by major category
SELECT
    Major_Category,
    SUM(Applications_Submitted) AS applications_submitted,
    SUM(First_Round_Interviews) AS first_round_interviews,
    SUM(Second_Round_Interviews) AS second_round_interviews,
    SUM(Offer_Received) AS offers
FROM applications
GROUP BY Major_Category
ORDER BY applications_submitted DESC;