# travel_data.py

DESTINATIONS = {

    # --------------------
    # KUMAUN REGION
    # --------------------

    "Nainital": {
        "region": "Kumaun",
        "cluster": "Nainital_Cluster",
        "min_days": 1,
        "avg_stay": 1800,
        "travel_time_from_rishikesh": 7
    },

    "Ranikhet": {
        "region": "Kumaun",
        "cluster": "Ranikhet_Cluster",
        "min_days": 1,
        "avg_stay": 1500,
        "travel_time_from_rishikesh": 8
    },

    "Almora": {
        "region": "Kumaun",
        "cluster": "Almora_Cluster",
        "min_days": 1,
        "avg_stay": 1500,
        "travel_time_from_rishikesh": 9
    },

    "Bhimtal": {
        "region": "Kumaun",
        "cluster": "Nainital_Cluster",
        "min_days": 1,
        "avg_stay": 1700,
        "travel_time_from_rishikesh": 7
    },

    # --------------------
    # GARHWAL REGION
    # --------------------

    "Rishikesh": {
        "region": "Garhwal",
        "cluster": "Rishikesh_Cluster",
        "min_days": 1,
        "avg_stay": 2000,
        "travel_time_from_rishikesh": 0
    },

    "Auli": {
        "region": "Garhwal",
        "cluster": "Joshimath_Cluster",
        "min_days": 1,
        "avg_stay": 2500,
        "travel_time_from_rishikesh": 9
    },

    "Joshimath": {
        "region": "Garhwal",
        "cluster": "Joshimath_Cluster",
        "min_days": 1,
        "avg_stay": 2200,
        "travel_time_from_rishikesh": 9
    },

    "Badrinath": {
        "region": "Garhwal",
        "cluster": "Badrinath_Cluster",
        "min_days": 2,
        "avg_stay": 2500,
        "travel_time_from_rishikesh": 10
    },

    "Kedarnath": {
        "region": "Garhwal",
        "cluster": "Kedarnath_Cluster",
        "min_days": 2,
        "avg_stay": 2000,
        "travel_time_from_rishikesh": 8,
        "requires_trek": True
    }

}