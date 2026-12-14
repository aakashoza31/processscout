import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
GROOVE_DIAMETER = 20.0
GROOVE_DEPTH = 3.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_MARGIN = 10.0
CHAMFER_DISTANCE = 0.5

profile = s3d.spline([(-30, -40), (30, -40), (30, 40), (0, 20), (-18, 0)], closed=True)
plate = s3d.extrude("Plate", profile, PLATE_THICKNESS)
s3d.hole(plate, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * BOLT_MARGIN, PLATE_LENGTH - 2 * BOLT_MARGIN))
s3d.pocket(plate, s3d.circle(GROOVE_DIAMETER), depth=GROOVE_DEPTH, on=plate.face("top"))