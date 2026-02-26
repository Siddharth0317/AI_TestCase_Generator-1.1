TRAIN_DATA = [

# ===================== LOGIN =====================

("User should login with valid credentials",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System must authenticate registered user",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Valid username and password should grant access",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Login must fail with incorrect password",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User enters credentials and clicks login button",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User signs in to the system",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Successful login should redirect to dashboard",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Incorrect login attempt must show error message",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System validates username before authentication",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Inactive user should not be able to login",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Login form should accept valid user data",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System denies access for wrong credentials",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User logs into account successfully",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Authentication must succeed with correct password",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Login process must validate both username and password",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System must prevent login with invalid data",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User login attempt should lock after three failures",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Login session should expire after timeout",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("System authenticates admin user",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("User must provide credentials to access system",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

# ===================== REGISTER =====================

("User should register using email and password",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System must create new account for valid user",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Registration should fail for duplicate email",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User signs up successfully",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System validates email format during signup",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Registration form should create new account",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User must enter required details to register",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System stores user profile after registration",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Account creation must verify unique username",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User completes signup process successfully",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Registration must reject weak password",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System should allow user to create account",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User enters personal details during registration",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("New account must be created successfully",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System sends verification email after signup",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Duplicate registration should display error",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User must confirm password during registration",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Signup process should validate input fields",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Registration page must handle invalid inputs",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User profile should be stored in database",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

# ===================== SEARCH =====================

("Search results should appear within 2 seconds",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("System displays relevant search results",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User searches product by name",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search must return matching items",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search functionality should handle special characters",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("No results found message must appear",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search results must load quickly",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("User enters keyword in search bar",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search feature retrieves data from database",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System must filter search results correctly",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

 # ===================== SEARCH (CONTINUED) =====================

("Search should be case insensitive",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User should see sorted search results",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search must support partial keyword matching",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System should return empty state if no results found",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search query must handle long input text",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search results must paginate correctly",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System retrieves matching products from database",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search functionality should support filters",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User searches using category filter",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search results must refresh dynamically",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

 # ===================== CRUD =====================

("Admin deletes user account",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("System updates user profile information",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User edits account details",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Admin creates new product entry",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("User removes item from cart",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Create operation must add new record",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Update operation should modify existing data",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Delete operation must remove record permanently",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System stores updated information successfully",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User modifies account settings",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System should not allow deleting non-existing record",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Update request must validate input fields",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User creates new entry in database",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System saves newly created product",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Admin updates product price",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

 # ===================== VALIDATION =====================

("System should display error for invalid email",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Form should not submit empty fields",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Invalid password must show error message",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Input data must be validated before submission",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Error message should appear for wrong input",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System rejects invalid phone number",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Application validates required fields",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Invalid format should trigger validation error",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Form must highlight incorrect entries",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System prevents submission with invalid data",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

 
 # ===================== AUTHORIZATION =====================

("Unauthorized user cannot access dashboard",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("Only admin can delete user",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("User without login cannot view profile",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("Access denied for guest user",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("Admin privileges required for this action",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("System restricts access based on role",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("User must login before accessing secure page",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("Role-based access control must be enforced",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("System denies unauthorized operations",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("User permissions must be validated",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":1}}),

] 