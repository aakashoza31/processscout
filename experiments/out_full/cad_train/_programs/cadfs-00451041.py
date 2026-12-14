import sand3d as s3d

OUTER_RADIUS = 15.875
HOLE_RADIUS = 3.175
HOLE_SPACING = 9.525
THICKNESS = 3.175

plate = s3d.extrude("Plate", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(0, 0), (0, HOLE_SPACING)])