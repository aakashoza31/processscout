import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 15.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
GROOVE_AXIAL_POSITION = THICKNESS / 2.0
SET_SCREW_HOLE_DIA = 4.0
SET_SCREW_OFFSET_ANGLE = 30.0

collar = s3d.extrude("Collar", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(collar, INNER_DIAMETER)
s3d.fillet(collar, FILLET_RADIUS, edges="top bottom")
groove = s3d.at(s3d.cylinder("GrooveCutter", INNER_DIAMETER + 2 * GROOVE_WIDTH, GROOVE_DEPTH), z=GROOVE_AXIAL_POSITION - GROOVE_DEPTH / 2)
s3d.cut(collar, groove)
screw_frames = s3d.ring(2, INNER_DIAMETER / 2 + GROOVE_WIDTH / 2, start=SET_SCREW_OFFSET_ANGLE, angle=180)
s3d.hole(collar, SET_SCREW_HOLE_DIA, on=screw_frames)