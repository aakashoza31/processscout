import sand3d as s3d

PLATE_WIDTH = 215.9
PLATE_DEPTH = 203.2
PLATE_THICKNESS = 19.05
TAP_HOLE_DIAMETER = 7.9375
DRILLED_HOLE_DIAMETER = 7 * 25.4 / 16

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
# Symmetric tap-hole coordinates, in millimetres, rounded to 0.01.
TAP_HOLE_POINTS = [(-95.25, -60.45), (-95.25, 60.45), (-55.63, -60.45), (-55.63, 60.45)]
s3d.hole(plate, TAP_HOLE_DIAMETER, on=TAP_HOLE_POINTS)
# Symmetric drilled-hole coordinates, in millimetres, to the same precision.
DRILLED_HOLE_POINTS = [(12.70, -63.50), (12.70, 63.50), (88.90, -63.50), (88.90, 63.50)]
s3d.hole(plate, DRILLED_HOLE_DIAMETER, on=DRILLED_HOLE_POINTS)