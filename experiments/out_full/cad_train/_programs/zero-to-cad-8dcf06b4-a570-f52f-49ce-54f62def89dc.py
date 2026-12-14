import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 4.0
FRAME_WIDTH = 10.0
FRAME_HEIGHT = 8.0
LEG_LEN_VERT = 45.0
LEG_LEN_HORIZ = 55.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 3.0
CHAMFER_DIST = 1.2

part = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
vertical_leg = s3d.at(s3d.box("Vertical leg", FRAME_WIDTH, LEG_LEN_VERT, FRAME_HEIGHT), z=BASE_THICKNESS)
horizontal_leg = s3d.at(s3d.box("Horizontal leg", LEG_LEN_HORIZ, FRAME_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, vertical_leg, horizontal_leg)
s3d.chamfer(part, CHAMFER_DIST, edges="side")
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH + BASE_THICKNESS / 2, on=[(0.0, -15.0), (0.0, 0.0), (0.0, 15.0), (-20.0, 0.0), (20.0, 0.0)])