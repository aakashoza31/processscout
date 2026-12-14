import sand3d as s3d

DEPTH = 25

# Surveyed outline vertices, translated to centre the bounding box; coordinates are millimetres.
OUTLINE_A = [
    (-28.87, -32.97),
    (-13.87, -32.97),
    (-1.87, -12.19),
    (16.91, -33.55),
    (30.87, -33.55),
    (30.87, -16.83),
    (12.16, -1.81),
    (24.88, 18.55),
]
OUTLINE_B = [
    (24.88, 33.55),
    (10.65, 28.80),
    (1.88, 6.46),
    (-15.90, 22.58),
    (-30.87, 24.88),
    (-30.87, 9.34),
    (-10.00, -3.15),
    (-28.87, -17.97),
]

s3d.extrude("ExtrudedProfile", s3d.poly(OUTLINE_A + OUTLINE_B), DEPTH)