import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 15.0
BASE_HEIGHT = 8.0
RELIEF_WIDTH = 20.0
RELIEF_DEPTH = 6.0
RELIEF_CUT_DEPTH = 4.0
RELIEF_CIRCLE_DIA = 8.0
RELIEF_CIRCLE_DEPTH = 3.0
CHAMFER = 0.5
HOLE_DIAMETER = 4.5
HOLE_DEPTH = 8.0
HOLE_OFFSET_Y = 2.5
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 1.5
RIB_OFFSET_Y = 0.0

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.chamfer(base, CHAMFER)
front = s3d.Frame((0, BASE_DEPTH / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
relief_x = BASE_WIDTH / 2 - RELIEF_WIDTH / 2
relief_frame = front.move(x=relief_x, y=BASE_HEIGHT / 2)
s3d.pocket(base, s3d.rect(RELIEF_WIDTH, RELIEF_DEPTH), depth=RELIEF_CUT_DEPTH, on=relief_frame)
s3d.hole(base, RELIEF_CIRCLE_DIA, depth=RELIEF_CIRCLE_DEPTH, on=relief_frame)
rib = s3d.at(s3d.box("Top rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=BASE_HEIGHT)
s3d.join(base, rib)
hole_frames = s3d.grid(2, 1, 30, on=front).move(y=BASE_HEIGHT/2 + HOLE_OFFSET_Y)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)