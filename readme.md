AlmaShines Sign Up Flow Testing Assignment:

1.Overview

This repository contains my submission for the AlmaShines SDET Take-Home Assignment.

The assignment focused on testing the Sign Up flow of the AlmaShines demo community platform.

Testing was performed using a combination of:

-Selenium WebDriver
-Python
-Pytest
-Page Object Model (POM)

In addition to automation, I performed manual exploratory testing and documented identified defects.

2.Prerequisites:
-Python 3.10+
-Google Chrome Browser 
 -ChromeDriver



3.Project Structure
almashines-signup-automation/
│
├── pages/
│   └── signup_page.py
│
├── tests/
│   ├── test_signup_page_loads.py
│   ├── test_new_user_reaches_signup_form.py
│   ├── test_existing_user_redirects_to_login.py
│   ├── test_password_mismatch_validation.py
│   └── test_password_minimum_length_validation.py
|-Screenshots/screenshots.jpg
├── conftest.py
├── requirements.txt
└── README.md
Automation Approach

Before implementing automation, I manually explored the complete signup flow to understand:

Critical user journeys
Business rules
Input validations
Potential failure scenarios

I prioritized automating scenarios that are:

Business critical
Frequently executed
Stable and repeatable
Valuable for regression testing


4.Automated Test Scenarios:

1. Signup Page Loads

Purpose:
Verify that the signup page loads successfully and the primary elements are available.

2. New User Reaches Signup Form

Purpose:
Verify that a new email address is able to proceed to the account creation step.

3. Existing User Redirects to Login

Purpose:
Verify the business rule that existing users should be redirected to the login flow instead of creating a duplicate account.

4. Password Mismatch Validation

Purpose:
Verify that users cannot continue when password and confirm password values do not match.

5. Password Minimum Length Validation

Purpose:
Verify enforcement of the minimum password length requirement.



5.Scenarios Covered Manually

The following scenarios were tested manually:

Email validation scenarios
OTP verification scenarios
OTP resend functionality
Role selection validation
Community association details
Terms and conditions validation
Navigation scenarios
Exploratory and edge-case testing
Why OTP Was Not Automated

OTP verification depends on external email delivery and mailbox access.

For this assignment, automation efforts were focused on application-side validations and business-critical flows that provide higher regression value and lower maintenance overhead.

OTP functionality was tested manually and documented in the manual test cases.



6.Bugs Identified
-BUG-001

Malformed email addresses are accepted during signup.

-BUG-002

First Name and Last Name fields accept invalid characters and numeric-only values.

-BUG-003

The system allows the same Year of Joining and Year of Passing Out for student roles.

## Bug Evidence

Screenshots supporting the reported defects can be found in the `screenshots/` directory.



7.How To Run
Install Dependencies
pip install -r requirements.txt
Execute All Tests
pytest
Execute Specific Test
pytest tests/test_signup_page_loads.py
Notes

This submission focuses on a balanced testing approach by combining:

Automation Testing
Manual Testing
Exploratory Testing
Defect Reporting

The goal was to maximize coverage of the signup flow while keeping the automation suite maintainable and meaningful.