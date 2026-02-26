TRAIN_DATA = [

# ================= LOGIN =================

("User logs into dashboard",
 {"entities":[
     (0,4,"ACTOR"),
     (15,24,"OBJECT")
 ]}),

("Admin accesses user account",
 {"entities":[
     (0,5,"ACTOR"),
     (15,27,"OBJECT")
 ]}),

("System denies access for invalid password",
 {"entities":[
     (0,6,"ACTOR"),
     (25,41,"CONDITION")
 ]}),

("User cannot login with incorrect credentials",
 {"entities":[
     (0,4,"ACTOR"),
     (23,44,"CONDITION")
 ]}),

("Inactive account should not allow login",
 {"entities":[
     (0,15,"CONDITION")
 ]}),

("User login session expires after 2 seconds",
 {"entities":[
     (0,4,"ACTOR"),
     (34,43,"TIME")
 ]}),

# ================= REGISTER =================

("User creates new account",
 {"entities":[
     (0,4,"ACTOR"),
     (17,24,"OBJECT")
 ]}),

("System stores user profile",
 {"entities":[
     (0,6,"ACTOR"),
     (14,26,"OBJECT")
 ]}),

("Registration fails for duplicate email",
 {"entities":[
     (23,38,"CONDITION")
 ]}),

("User submits registration form",
 {"entities":[
     (0,4,"ACTOR"),
     (13,30,"OBJECT")
 ]}),

("Weak password should not create account",
 {"entities":[
     (0,13,"CONDITION"),
     (30,37,"OBJECT")
 ]}),

# ================= SEARCH =================

("User searches product",
 {"entities":[
     (0,4,"ACTOR"),
     (13,20,"OBJECT")
 ]}),

("Search results load within 3 seconds",
 {"entities":[
     (0,14,"OBJECT"),
     (27,36,"TIME")
 ]}),

("System retrieves search results",
 {"entities":[
     (0,6,"ACTOR"),
     (17,31,"OBJECT")
 ]}),

("Search page displays product list",
 {"entities":[
     (0,11,"OBJECT"),
     (21,33,"OBJECT")
 ]}),

("No results found message appears",
 {"entities":[
     (0,16,"CONDITION")
 ]}),

# ================= CRUD =================

("Admin deletes user record",
 {"entities":[
     (0,5,"ACTOR"),
     (14,25,"OBJECT")
 ]}),

("System updates product details",
 {"entities":[
     (0,6,"ACTOR"),
     (15,30,"OBJECT")
 ]}),

("User modifies profile settings",
 {"entities":[
     (0,4,"ACTOR"),
     (14,30,"OBJECT")
 ]}),

("Admin removes inactive users",
 {"entities":[
     (0,5,"ACTOR"),
     (14,29,"OBJECT")
 ]}),

("System prevents deletion of non existing record",
 {"entities":[
     (27,46,"CONDITION")
 ]}),

# ================= VALIDATION =================

("System shows error for invalid email",
 {"entities":[
     (0,6,"ACTOR"),
     (21,34,"CONDITION")
 ]}),

("Form rejects empty fields",
 {"entities":[
     (13,25,"CONDITION")
 ]}),

("Application blocks incorrect password",
 {"entities":[
     (0,11,"ACTOR"),
     (19,37,"CONDITION")
 ]}),

("Invalid format should display error",
 {"entities":[
     (0,14,"CONDITION")
 ]}),

("System validates user input",
 {"entities":[
     (0,6,"ACTOR"),
     (16,26,"OBJECT")
 ]}),

# ================= PERFORMANCE =================

("Dashboard loads within 2 seconds",
 {"entities":[
     (0,9,"OBJECT"),
     (22,31,"TIME")
 ]}),

("System responds in 1 second",
 {"entities":[
     (0,6,"ACTOR"),
     (17,25,"TIME")
 ]}),

("Application processes request in 3 seconds",
 {"entities":[
     (0,11,"ACTOR"),
     (30,39,"TIME")
 ]}),

("Search results appear within 2 seconds",
 {"entities":[
     (0,14,"OBJECT"),
     (27,36,"TIME")
 ]}),

# ================= AUTHORIZATION =================

("Unauthorized user cannot access dashboard",
 {"entities":[
     (0,18,"ACTOR"),
     (33,42,"OBJECT")
 ]}),

("Only admin can delete account",
 {"entities":[
     (5,10,"ACTOR"),
     (21,28,"OBJECT")
 ]}),

("Guest user cannot view profile page",
 {"entities":[
     (0,10,"ACTOR"),
     (22,34,"OBJECT")
 ]}),

("System restricts access to admin panel",
 {"entities":[
     (0,6,"ACTOR"),
     (27,38,"OBJECT")
 ]}),
# ================= EXTRA HIGH-QUALITY SAMPLES =================

# ---- LOGIN VARIATIONS ----

("Registered user accesses dashboard",
 {"entities":[
     (0,15,"ACTOR"),
     (24,33,"OBJECT")
 ]}),

("Admin logs into admin panel",
 {"entities":[
     (0,5,"ACTOR"),
     (15,26,"OBJECT")
 ]}),

("User cannot access account due to inactive account",
 {"entities":[
     (0,4,"ACTOR"),
     (19,26,"OBJECT"),
     (34,49,"CONDITION")
 ]}),

("System blocks login for incorrect password",
 {"entities":[
     (0,6,"ACTOR"),
     (23,41,"CONDITION")
 ]}),

# ---- REGISTER VARIATIONS ----

("User creates profile account",
 {"entities":[
     (0,4,"ACTOR"),
     (13,28,"OBJECT")
 ]}),

("System saves new user account",
 {"entities":[
     (0,6,"ACTOR"),
     (17,29,"OBJECT")
 ]}),

("Duplicate email should not create account",
 {"entities":[
     (0,15,"CONDITION"),
     (32,39,"OBJECT")
 ]}),

("Weak password prevents account creation",
 {"entities":[
     (0,13,"CONDITION"),
     (23,40,"OBJECT")
 ]}),

# ---- SEARCH VARIATIONS ----

("User views search results",
 {"entities":[
     (0,4,"ACTOR"),
     (11,25,"OBJECT")
 ]}),

("Search results display within 2 seconds",
 {"entities":[
     (0,14,"OBJECT"),
     (29,38,"TIME")
 ]}),

("System retrieves product list",
 {"entities":[
     (0,6,"ACTOR"),
     (17,29,"OBJECT")
 ]}),

("Search results should refresh in 3 seconds",
 {"entities":[
     (0,14,"OBJECT"),
     (32,41,"TIME")
 ]}),

# ---- CRUD VARIATIONS ----

("Admin updates user record",
 {"entities":[
     (0,5,"ACTOR"),
     (14,25,"OBJECT")
 ]}),

("System deletes old database record",
 {"entities":[
     (0,6,"ACTOR"),
     (18,33,"OBJECT")
 ]}),

("User edits profile information",
 {"entities":[
     (0,4,"ACTOR"),
     (11,30,"OBJECT")
 ]}),

("Admin removes expired account",
 {"entities":[
     (0,5,"ACTOR"),
     (14,29,"OBJECT")
 ]}),

# ---- VALIDATION VARIATIONS ----

("Invalid password should show error",
 {"entities":[
     (0,16,"CONDITION")
 ]}),

("Empty fields must trigger validation error",
 {"entities":[
     (0,12,"CONDITION")
 ]}),

("Incorrect credentials block login",
 {"entities":[
     (0,20,"CONDITION")
 ]}),

("System detects invalid input",
 {"entities":[
     (0,6,"ACTOR"),
     (15,28,"CONDITION")
 ]}),

# ---- PERFORMANCE VARIATIONS ----

("Profile page loads within 3 seconds",
 {"entities":[
     (0,12,"OBJECT"),
     (25,34,"TIME")
 ]}),

("System completes request in 2 seconds",
 {"entities":[
     (0,6,"ACTOR"),
     (26,35,"TIME")
 ]}),

("Search results load in 1 second",
 {"entities":[
     (0,14,"OBJECT"),
     (23,31,"TIME")
 ]}),

("Application responds within 2 seconds",
 {"entities":[
     (0,11,"ACTOR"),
     (26,35,"TIME")
 ]}),

# ---- AUTHORIZATION VARIATIONS ----

("Guest user cannot access account",
 {"entities":[
     (0,10,"ACTOR"),
     (25,32,"OBJECT")
 ]}),

("Unauthorized user cannot view dashboard",
 {"entities":[
     (0,18,"ACTOR"),
     (30,39,"OBJECT")
 ]}),

("Admin only access to admin panel",
 {"entities":[
     (0,5,"ACTOR"),
     (21,32,"OBJECT")
 ]}),

("System restricts guest access to profile page",
 {"entities":[
     (0,6,"ACTOR"),
     (33,45,"OBJECT")
 ]}),
]