def generate_test_case(intent, entities):

    if intent == "LOGIN":
        return {
            "title": "Login Functionality Test",
            "steps": [
                "Open application",
                "Enter username",
                "Enter password",
                "Click login button",
                "Verify login success"
            ],
            "expected": "User should be logged in successfully"
        }

    elif intent == "REGISTER":
        return {
            "title": "User Registration Test",
            "steps": [
                "Open registration page",
                "Enter username",
                "Enter email",
                "Enter password",
                "Click submit button",
                "Verify registration success"
            ],
            "expected": "User account should be created successfully"
        }

    elif intent == "SEARCH":
        return {
            "title": "Search Functionality Test",
            "steps": [
                "Open application",
                "Enter search keyword",
                "Click search button",
                "Verify search results displayed"
            ],
            "expected": "Relevant search results should be displayed"
        }

    elif intent == "CRUD":
        return {
            "title": "CRUD Operation Test",
            "steps": [
                "Open application",
                "Navigate to data management page",
                "Enter new data",
                "Click save button",
                "Verify data saved successfully"
            ],
            "expected": "Data should be created or updated successfully"
        }

    elif intent == "VALIDATION":
        return {
            "title": "Input Validation Test",
            "steps": [
                "Open application",
                "Enter invalid input",
                "Click submit button",
                "Verify validation error message"
            ],
            "expected": "Appropriate validation error should be displayed"
        }

    elif intent == "AUTHORIZATION":
        return {
            "title": "Authorization Test",
            "steps": [
                "Open application",
                "Login with restricted user",
                "Attempt restricted action",
                "Verify access denied message"
            ],
            "expected": "User should not be allowed to access restricted resource"
        }

    else:
        return {
            "title": "Generic Test Case",
            "steps": [
                "Open application",
                "Perform action",
                "Verify expected behavior"
            ],
            "expected": "System should behave as expected"
        }