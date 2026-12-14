import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
EDGE_FILLET = 2.0
CHAMFER_BASE = 0.4
FRAME_OUTER_WIDTH = 70.0
FRAME_OUTER_HEIGHT = 50.0
FRAME_HEIGHT = 12.0
INNER_WIDTH = 50.0
INNER_HEIGHT = 30.0
INNER_OFFSET_Y = 10.0
CHAMFER_TOP = 0.5
HOLE_DIAMETER = 5.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.fillet(base, EDGE_FILLET, edges="side")
s3d.chamfer(base, CHAMFER_BASE, edges="bottom")
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER_WIDTH, FRAME_OUTER_HEIGHT), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
opening = s3d.at(s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), BASE_THICKNESS + FRAME_HEIGHT + 2.0), y=-INNER_OFFSET_Y)
s3d.cut(base, opening)
s3d.hole(base, HOLE_DIAMETER, on=[(-20.0, -15.0), (20.0, -15.0), (-20.0, 0.0), (20.0, 0.0), (-20.0, 15.0), (20.0, 15.0), (0.0, 0.0)])
s3d.chamfer(base, CHAMFER_TOP, edges="top")