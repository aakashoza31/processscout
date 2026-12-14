import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_THICKNESS = 5.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 5.5
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 0.8

part = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH), FRAME_HEIGHT), z=BASE_THICKNESS)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(FRAME_OUTER_LENGTH - 2 * FRAME_THICKNESS, FRAME_OUTER_WIDTH - 2 * FRAME_THICKNESS), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(frame, cavity)
s3d.join(part, frame)
s3d.chamfer(part, CHAMFER_SIZE, edges="top")
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.hole(part, HOLE_DIAMETER, on=[(-20.0, -15.0), (-20.0, 0.0), (-20.0, 15.0), (0.0, -7.5), (0.0, 7.5), (20.0, -12.0), (20.0, 12.0)])