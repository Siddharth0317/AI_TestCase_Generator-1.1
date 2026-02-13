TRAIN_DATA = [

# ================= LOGIN =================
("User should login with valid credentials",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User logs in successfully using correct username and password",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System should authenticate registered user",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Login must fail with incorrect password",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User enters credentials and clicks login button",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User signs in to the system",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Valid login should redirect to dashboard",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User authentication must be successful",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System validates username and password",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User attempts to login with valid data",
 {"cats": {"LOGIN":1,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

# ================= REGISTER =================
("User should register using email and password",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System saves new user account",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User signs up successfully",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Registration form should create new account",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("New user account must be created",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User enters details and submits registration",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Email verification is required during signup",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System should allow new account creation",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Registration should fail for duplicate email",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User creates profile successfully",
 {"cats": {"LOGIN":0,"REGISTER":1,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

# ================= SEARCH =================
("Search results should appear within 2 seconds",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("User searches for a product",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System must display relevant search results",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Search functionality should return matching items",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User enters keyword in search bar",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

# ================= CRUD =================
("Admin deletes user account",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System updates user profile",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User edits account details",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Admin creates new product entry",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("User removes item from cart",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":1,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":0}}),

# ================= VALIDATION =================
("System should display error for invalid email",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Invalid password must show error message",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Form should not submit empty fields",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("System validates input data",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

("Error message must appear for wrong input",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":1,"PERFORMANCE":0,"AUTHORIZATION":0}}),

# ================= PERFORMANCE =================
("Application should load within 3 seconds",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("System response time must be under 2 seconds",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("Page should render quickly",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

("Search results must load fast",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":1,"CRUD":0,"VALIDATION":0,"PERFORMANCE":1,"AUTHORIZATION":0}}),

# ================= AUTHORIZATION =================
("Unauthorized user cannot access dashboard",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("Only admin can delete user",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("User without login cannot view profile",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}}),

("Access denied for guest user",
 {"cats": {"LOGIN":0,"REGISTER":0,"SEARCH":0,"CRUD":0,"VALIDATION":0,"PERFORMANCE":0,"AUTHORIZATION":1}})
]