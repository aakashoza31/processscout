import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
PLATFORM_THICKNESS = 8.0
LEG_THICKNESS = 15.0
PLATFORM_WIDTH = 60.0
PLATFORM_DEPTH = 60.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
CHAMFER_SIZE = 1.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
vertical_leg = s3d.at(s3d.box("vertical_leg", LEG_THICKNESS, PLATFORM_DEPTH, PLATFORM_THICKNESS), z=BASE_THICKNESS)
horizontal_leg = s3d.at(s3d.box("horizontal_leg", PLATFORM_WIDTH, LEG_THICKNESS, PLATFORM_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, vertical_leg, horizontal_leg)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, 0, BASE_THICKNESS + PLATFORM_THICKNESS))