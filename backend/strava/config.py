# Commute detection settings

# City coordinates (lat, lon)
CITY_A = {"name": "Geispolsheim", "lat": 48.5147, "lon": 7.6467}
CITY_B = {"name": "Strasbourg", "lat": 48.5734, "lon": 7.7521}

# Maximum distance (km) from city center to count as "in that city"
RADIUS_KM = 5

# Work hours filter (Europe/Paris local time)
WORK_HOUR_START = 7
WORK_HOUR_END = 19
TIMEZONE = "Europe/Paris"

# Reimbursement rate (€/km)
RATE_PER_KM = 0.25

# Activities that match the commute rules but must not be reimbursed, by
# Strava activity id. Kept here rather than in activities.json, which is
# rebuilt on every import.
EXCLUDED_ACTIVITY_IDS = {
    18984296465,  # 2026-06-19 14:10, roller 2.9 km: partial return, rest by other means
}
