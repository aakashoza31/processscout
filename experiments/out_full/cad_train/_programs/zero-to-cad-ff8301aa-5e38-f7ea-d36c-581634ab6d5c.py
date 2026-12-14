import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 20.0
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 10.0
POCKET_RECT_WIDTH = 20.0
POCKET_RECT_LENGTH = 30.0
POCKET_CIRCLE_RADIUS = 8.0
POCKET_DEPTH = 5.0
HOLE_RADIUS = 3.0
HOLE_DEPTH = 12.0
HOLE_COUNT = 8
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

part = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=BASE_HEIGHT)
s3d.join(part, flange)
pocket = s3d.at(s3d.box("internal pocket", POCKET_RECT_WIDTH, POCKET_RECT_LENGTH, POCKET_DEPTH), z=BASE_HEIGHT - 2)
s3d.cut(part, pocket)
island = s3d.at(s3d.cylinder("pocket island", POCKET_CIRCLE_RADIUS * 2, POCKET_DEPTH), z=BASE_HEIGHT + FLANGE_THICKNESS - POCKET_DEPTH)
s3d.join(part, island)
hole_frames = s3d.ring(HOLE_COUNT, BASE_RADIUS - HOLE_RADIUS - 2.0).turn(rx=90)
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=hole_frames.move(z=BASE_HEIGHT / 2))