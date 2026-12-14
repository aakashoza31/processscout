import sand3d as s3d

OUTER_RADIUS = 150.0
CENTER_HOLE_RADIUS = 15.0
PLATE_THICKNESS = 3.0
TOOTH_COUNT = 24

plate = s3d.extrude("toothed_plate", s3d.circle(2 * OUTER_RADIUS), PLATE_THICKNESS)
# One peripheral relief sketch, with coordinates rounded to 0.01 mm, repeated around the rim.
RELIEF_OUTLINE = [
    (0.00, 150.50),
    (-5.15, 145.75),
    (-4.55, 138.90),
    (3.83, 136.64),
    (9.95, 140.02),
    (12.58, 145.02),
    (16.72, 146.95),
    (23.85, 148.60),
    (10.16, 150.16),
]
relief = s3d.extrude("peripheral_relief", s3d.poly(RELIEF_OUTLINE), PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(relief, on=s3d.ring(TOOTH_COUNT, 0)))
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)