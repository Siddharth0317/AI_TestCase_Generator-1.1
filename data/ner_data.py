TRAIN_DATA = [
    (
        "User should login with valid credentials",
        {"entities": [
            (0,4,"ACTOR"),
            (12,17,"ACTION"),
            (23,39,"CONDITION")
        ]}
    ),
    (
        "Search results should appear within 2 seconds",
        {"entities":[
            (0,6,"ACTION"),
            (32,40,"TIME")
        ]}
    )
]