BRIEF = {
    "goal": "Take a percentage off a booking total so the salon can run promotions.",
    "acceptance": [
        ((4000, 25), 3000),
        ((45, 10), 41),  # exactly 40.5, and half a cent rounds up
        ((4000, 100), 0),
        ((4000, 0), 4000),
    ],
    "files_allowed": ["pricing.py", "test_pricing.py"],
    "out_of_scope": ["Discount codes", "Changing how prices are displayed"],
}
