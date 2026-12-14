import sand3d as s3d
BASE_WIDTH = 80.0
BASE_HEIGHT = 60.0
BASE_DEPTH = 20.0
CHAMFER = 1.0
SHELL_THICKNESS = 2.0
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 10.0
SLOT_DEPTH = 5.0
CLEARANCE_HOLE_DIAMETER = 6.0
body = s3d.box("WallMountClamp", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH)
s3d.chamfer(body, CHAMFER, angle=30)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=body.face("top"))
s3d.hole(body, CLEARANCE_HOLE_DIAMETER, depth=BASE_DEPTH, on=(0, 0))