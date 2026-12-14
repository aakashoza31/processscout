import sand3d as s3d

RADIUS = 74.7
DEPTH = 152.4
OFFSET = 25.4
FILLET_RADIUS = 63.5

# Meridian uses exact 30-degree samples on both quarter-circle rounds.
PROFILE = [(0, 0), (11.20, 0), (42.95, 8.56), (66.15, 31.75), (74.70, 63.50), (74.70, 88.90), (74.70, 96.26), (66.15, 120.65), (42.95, 143.84), (11.20, 152.40), (0, 152.40)]
body = s3d.revolve("RoundedExtrusion", PROFILE)
