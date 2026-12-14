import sand3d as s3d

EXTRUSION_DEPTH = 76.2

# Centred XY coordinates in mm of the four original quadrilateral sketch vertices, rounded to 0.01 mm.
PROFILE_POINTS = [
    (-38.81, -28.88),
    (-7.71, 10.42),
    (38.81, 28.88),
    (-9.26, 12.44),
]
profile = s3d.poly(PROFILE_POINTS)
shape = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)