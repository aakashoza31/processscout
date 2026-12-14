import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 24.0
FRAME_HEIGHT = 10.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.2
HOLE_DEPTH = BASE_THICKNESS + FRAME_HEIGHT

plate = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rim = s3d.at(s3d.tube("raised rim", OUTER_RADIUS * 2, INNER_RADIUS * 2, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, rim)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-30.0, -20.0), (-30.0, 20.0), (-10.0, -30.0), (-10.0, 30.0), (10.0, -30.0), (10.0, 30.0), (30.0, -20.0), (30.0, 20.0)])
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=30)