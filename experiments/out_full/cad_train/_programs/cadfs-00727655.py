import sand3d as s3d

SMALL_FLANGE_THICKNESS = 12.7
SHAFT_LENGTH = 152.4
SHAFT_RADIUS = 29.53
LARGE_FLANGE_THICKNESS = 12.7
OVERLAP = 0.001

# Source-traced small-flange outline profile coordinates in millimetres, rounded to 0.01.
SMALL_FLANGE_OUTLINE = [
    (-11.87, 40.42),
    (11.87, 40.42),
    (31.84, 27.59),
    (41.70, 6.00),
    (38.32, -17.50),
    (22.78, -35.44),
    (0, -42.13),
    (-22.78, -35.44),
    (-38.32, -17.50),
    (-41.70, 6.00),
    (-31.84, 27.59),
]
# Source-traced large-flange outline profile coordinates in millimetres, rounded to 0.01.
LARGE_FLANGE_OUTLINE = [
    (2.07, 51.15),
    (45.34, 23.78),
    (43.27, -27.37),
    (-2.07, -51.15),
    (-45.34, -23.78),
    (-43.27, 27.37),
]

small_flange = s3d.extrude("SmallFlange", s3d.poly(SMALL_FLANGE_OUTLINE), SMALL_FLANGE_THICKNESS)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH + 2 * OVERLAP), z=SMALL_FLANGE_THICKNESS - OVERLAP)
large_flange = s3d.at(s3d.extrude("LargeFlange", s3d.poly(LARGE_FLANGE_OUTLINE), LARGE_FLANGE_THICKNESS), z=SMALL_FLANGE_THICKNESS + SHAFT_LENGTH)
s3d.join(small_flange, shaft, large_flange)