# test_4_parameterize.py
import pytest
from models import Student

# THE FEATURE: @pytest.mark.parametrize
# We give it a list of (GPA, Expected_Result) pairs to test multiple scenarios at once.
@pytest.mark.parametrize("test_gpa, expected_eligibility", [
    (3.5, True),   # Safe pass
    (3.0, True),   # Exact boundary (Edge case)
    (2.9, False),  # Just below boundary (Edge case)
    (1.5, False)   # Safe fail
])
def test_eligibility_boundaries(test_gpa, expected_eligibility):
    # 1. Setup a dummy student with the GPA from our list
    student = Student("IT_TEST", "Test User", test_gpa)
    
    # 2. Assert that the system's logic matches our expected result
    assert student.is_eligible() == expected_eligibility