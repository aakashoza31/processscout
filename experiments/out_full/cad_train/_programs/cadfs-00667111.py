import sand3d as s3d

EXTRUDE_OFFSET = 25
DEPTH = 25
CORNER_RADIUS = 35

# Source sketch vertices in millimetres, rounded to 0.01.
PROFILE_POINTS = [(0, 0), (200, 0), (264.25, 239.78), (650.39, 136.31), (700, 0), (912.84, 0), (829.40, 229.23), (1095.50, 799.87), (914.24, 884.40), (660.67, 340.61), (129.41, 482.96)]
profile = s3d.poly(PROFILE_POINTS, fillet=CORNER_RADIUS)
part = s3d.extrude("Profile", profile, DEPTH)
s3d.at(part, x=-547.3148, y=-436.4396, z=0)
