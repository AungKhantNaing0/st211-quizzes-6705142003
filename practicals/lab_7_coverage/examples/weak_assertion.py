# This test executes a function without checking its result.
# It is intentionally excluded from the normal test run.
from practicals.lab_7_coverage.shipping import calculate_shipping

def test_executed_without_checking_result():
    calculate_shipping(12)
