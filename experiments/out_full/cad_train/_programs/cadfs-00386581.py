import sand3d as s3d

THICKNESS = 3.175
HOLE_DIAMETER = 3.175
HOLE_X = -30.23
HOLE_Y = 0

# Traced outline coordinates in millimetres, translated to centre the bounding box and rounded to 0.01.
outline = [
    (18.04, -12.44),
    s3d.arc(through=(33.27, 0), to=(18.04, 12.44)),
    (18.16, 12.47),
    (-29.59, 2.98),
    s3d.arc(through=(-33.27, 0), to=(-29.59, -2.98)),
    (18.16, -12.47),
]
plate = s3d.extrude("Plate", s3d.poly(outline), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))