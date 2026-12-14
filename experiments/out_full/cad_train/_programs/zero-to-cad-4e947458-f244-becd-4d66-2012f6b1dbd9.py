import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
TOP_WIDTH = 50.0
TOP_DEPTH = 30.0
HEIGHT = 70.0
STEPS = 7
RIB_COUNT = 3
RIB_THICKNESS = 4.0
RIB_HEIGHT = HEIGHT * 0.9
HOLE_DIAMETER = 12.0
CHAMFER_DIST = 1.0

body = s3d.loft("BracketBody", s3d.at(s3d.rect(BASE_WIDTH, BASE_DEPTH), z=HEIGHT * 0.4), s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), z=HEIGHT * 1.4))
s3d.chamfer(body, CHAMFER_DIST)
ribs = s3d.at(s3d.box("Rib", BASE_DEPTH / 2, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, BASE_WIDTH / (RIB_COUNT + 1)).move(x=BASE_WIDTH / (RIB_COUNT + 1) / 2), z=HEIGHT * 0.45 - RIB_HEIGHT / 2)
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, on=(0, 0))