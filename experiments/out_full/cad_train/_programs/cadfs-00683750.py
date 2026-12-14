import sand3d as s3d

CENTER_X = 30.0
CENTER_Y = 14.54
PROFILE_RADIUS = 34
DEPTH = 25

# Six exact-profile sketch vertices relative to their bounding-box centre, in mm.
profile = [(-0.12, 39.26), (33.94, 19.74), (34.06, -19.52), (0.12, -39.26), (-33.94, -19.74), (-34.06, 19.52)]
prism = s3d.extrude("Hexagonal prism", s3d.poly(profile), DEPTH)