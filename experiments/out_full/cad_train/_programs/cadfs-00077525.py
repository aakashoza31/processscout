import sand3d as s3d

OUTER_RADIUS = 24.1
HOLE_RADIUS = 1.05
HOLE_SPACING = 19.0
THICKNESS = 2.0
CHAMFER_WIDTH = 1.0

body = s3d.cylinder("ParametricChamferedDisk", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(0, HOLE_SPACING), (0, -HOLE_SPACING)], csk=(2 * (HOLE_RADIUS + CHAMFER_WIDTH), 90))