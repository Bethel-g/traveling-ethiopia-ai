ethiopia_cost_graph = {
    "Addis Ababa": {"Adama": 3, "Ambo": 5, "Debre Birhan": 4},

    "Adama": {"Addis Ababa": 3, "Batu": 4, "Dire Dawa": 8},
    "Ambo": {"Addis Ababa": 5, "Wolkite": 6, "Nekemte": 5},

    "Debre Birhan": {"Addis Ababa": 4, "Debre Sina": 3},
    "Debre Sina": {"Debre Birhan": 3, "Kemise": 4},
    "Kemise": {"Debre Sina": 4, "Dessie": 3},
    "Dessie": {"Kemise": 3, "Woldia": 4},

    "Woldia": {"Dessie": 4, "Lalibela": 5, "Gondar": 6},
    "Lalibela": {"Woldia": 5},

    "Gondar": {"Woldia": 6, "Axum": 7},
    "Axum": {"Gondar": 7},

    "Dire Dawa": {"Adama": 8, "Harar": 2},
    "Harar": {"Dire Dawa": 2, "Babile": 3},
    "Babile": {"Harar": 3},

    "Wolkite": {"Ambo": 6, "Jimma": 4},
    "Jimma": {"Wolkite": 4, "Bonga": 4},
    "Bonga": {"Jimma": 4, "Arba Minch": 6},
    "Arba Minch": {"Bonga": 6, "Hawassa": 6},

    "Batu": {"Adama": 4, "Shashemene": 3},
    "Shashemene": {"Batu": 3, "Bale": 4, "Hawassa": 2},
    "Hawassa": {"Shashemene": 2, "Arba Minch": 6},

    "Bale": {"Shashemene": 4, "Sof Oumer": 3},
    "Sof Oumer": {"Bale": 3},
}
