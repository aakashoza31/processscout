import sand3d as s3d

THICKNESS = 6.5
HOLE_DIAMETER = 8.3
HOLE_DEPTH = THICKNESS + 2.0

# Six outline vertices translated upward to centre the original sketch on the origin; coordinates in mm, rounded to 0.01.
profile = [
    (0.00, 78.19),
    (-120.00, 46.04),
    (-120.00, -78.19),
    (0.00, -46.04),
    (120.00, -78.19),
    (120.00, 46.04),
]
# Ten drilled-hole centres from the source sketch, translated with the outline; coordinates in mm, rounded to 0.01.
hole_centers = [
    (-90.00, 33.37),
    (-41.70, 46.31),
    (-79.65, -5.26),
    (-31.35, 7.68),
    (-69.29, -43.90),
    (41.70, 46.31),
    (90.00, 33.37),
    (79.65, -5.26),
    (69.29, -43.90),
    (31.35, 7.68),
]

plate = s3d.extrude("ParametricPlate", profile, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_centers)