import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 5.0
RAISED_THICKNESS = 5.0
FRAME_WIDTH = 5.0
INNER_DIAMETER = BASE_DIAMETER - 2 * FRAME_WIDTH
SCREW_HOLE_RADIUS = 2.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("hexagonal frame", s3d.polygon(6, BASE_DIAMETER), BASE_THICKNESS + RAISED_THICKNESS)
cavity = s3d.at(s3d.extrude("frame cavity", s3d.polygon(6, INNER_DIAMETER), RAISED_THICKNESS + BASE_THICKNESS), z=BASE_THICKNESS)
s3d.cut(base, cavity)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.hole(base, 2 * SCREW_HOLE_RADIUS, on=s3d.ring(6, BASE_DIAMETER / 2))