import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
HOLE_COUNT = 5

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=FILLET_RADIUS), BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=45)
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=s3d.grid(HOLE_COUNT, 1, BASE_WIDTH / (HOLE_COUNT + 1)))
notch = s3d.at(s3d.cylinder("side_notch_tool", BASE_DEPTH / 2, BASE_HEIGHT), x=BASE_WIDTH / 2 - BASE_HEIGHT / 2, y=-BASE_DEPTH / 4, z=0, ry=90)
s3d.cut(base, notch)