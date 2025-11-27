"""Mock data simulating Sportradar Tennis API responses.

- competitions_mock: competitions + categories
- complexes_mock: complexes + venues
- doubles_rankings_mock: doubles competitor rankings
"""

competitions_mock = {
    "competitions": [
        {
            "id": "comp-atp-vienna-2024",
            "name": "ATP Vienna 2024",
            "type": "singles",
            "gender": "men",
            "parent_id": None,
            "category": {
                "id": "cat-atp-tour",
                "name": "ATP Tour"
            }
        },
        {
            "id": "comp-atp-vienna-doubles-2024",
            "name": "ATP Vienna Doubles 2024",
            "type": "doubles",
            "gender": "men",
            "parent_id": "comp-atp-vienna-2024",
            "category": {
                "id": "cat-atp-tour",
                "name": "ATP Tour"
            }
        },
        {
            "id": "comp-wta-madrid-2024",
            "name": "WTA Madrid 2024",
            "type": "singles",
            "gender": "women",
            "parent_id": None,
            "category": {
                "id": "cat-wta-tour",
                "name": "WTA Tour"
            }
        },
        {
            "id": "comp-itf-men-01",
            "name": "ITF Men Futures 1",
            "type": "singles",
            "gender": "men",
            "parent_id": None,
            "category": {
                "id": "cat-itf-men",
                "name": "ITF Men"
            }
        },
        {
            "id": "comp-itf-men-doubles-01",
            "name": "ITF Men Futures Doubles 1",
            "type": "doubles",
            "gender": "men",
            "parent_id": "comp-itf-men-01",
            "category": {
                "id": "cat-itf-men",
                "name": "ITF Men"
            }
        }
    ]
}

complexes_mock = {
    "complexes": [
        {
            "id": "cplx-wiener-stadthalle",
            "name": "Wiener Stadthalle",
            "venues": [
                {
                    "id": "ven-vienna-center",
                    "name": "Center Court Vienna",
                    "city_name": "Vienna",
                    "country_name": "Austria",
                    "country_code": "AUT",
                    "timezone": "Europe/Vienna"
                },
                {
                    "id": "ven-vienna-court1",
                    "name": "Court 1 Vienna",
                    "city_name": "Vienna",
                    "country_name": "Austria",
                    "country_code": "AUT",
                    "timezone": "Europe/Vienna"
                }
            ]
        },
        {
            "id": "cplx-caja-magica",
            "name": "Caja Mágica",
            "venues": [
                {
                    "id": "ven-madrid-center",
                    "name": "Madrid Center Court",
                    "city_name": "Madrid",
                    "country_name": "Spain",
                    "country_code": "ESP",
                    "timezone": "Europe/Madrid"
                }
            ]
        }
    ]
}

doubles_rankings_mock = {
    "rankings": [
        {
            "type": "doubles",
            "competitors": [
                {
                    "rank": 1,
                    "movement": 0,
                    "points": 8200,
                    "competitions_played": 21,
                    "competitor": {
                        "id": "comp-player-ram",
                        "name": "Rajeev Ram",
                        "country": "United States",
                        "country_code": "USA",
                        "abbreviation": "R. Ram"
                    }
                },
                {
                    "rank": 2,
                    "movement": 1,
                    "points": 7950,
                    "competitions_played": 22,
                    "competitor": {
                        "id": "comp-player-salisbury",
                        "name": "Joe Salisbury",
                        "country": "United Kingdom",
                        "country_code": "GBR",
                        "abbreviation": "J. Salisbury"
                    }
                },
                {
                    "rank": 3,
                    "movement": -1,
                    "points": 7800,
                    "competitions_played": 20,
                    "competitor": {
                        "id": "comp-player-mektic",
                        "name": "Nikola Mektic",
                        "country": "Croatia",
                        "country_code": "CRO",
                        "abbreviation": "N. Mektic"
                    }
                },
                {
                    "rank": 4,
                    "movement": 0,
                    "points": 7700,
                    "competitions_played": 19,
                    "competitor": {
                        "id": "comp-player-pavic",
                        "name": "Mate Pavic",
                        "country": "Croatia",
                        "country_code": "CRO",
                        "abbreviation": "M. Pavic"
                    }
                },
                {
                    "rank": 5,
                    "movement": 2,
                    "points": 7600,
                    "competitions_played": 18,
                    "competitor": {
                        "id": "comp-player-klaasen",
                        "name": "Raven Klaasen",
                        "country": "South Africa",
                        "country_code": "RSA",
                        "abbreviation": "R. Klaasen"
                    }
                },
                {
                    "rank": 6,
                    "movement": 0,
                    "points": 7550,
                    "competitions_played": 17,
                    "competitor": {
                        "id": "comp-player-venus",
                        "name": "Michael Venus",
                        "country": "New Zealand",
                        "country_code": "NZL",
                        "abbreviation": "M. Venus"
                    }
                }
            ]
        }
    ]
}
