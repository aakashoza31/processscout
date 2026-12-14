import sand3d as s3d

PLATE_THICKNESS = 5.0
HOLE_RADIUS = 3.23

# Measured asymmetric sketch outline and hole centres, centred on the XY bounding box and rounded to 0.01 mm.
OUTLINE = [(-12.94, 25.88), (-0.02, 25.91), (12.89, 25.93), (12.94, 0.84), (7.22, -5.28), (7.26, -25.90), (0.15, -25.93), (-12.84, -25.93)]
HOLE_CENTRES = [(6.60, 0.84), (8.00, 21.62), (-8.64, 21.62)]

plate = s3d.extrude("Plate", s3d.poly(OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES)