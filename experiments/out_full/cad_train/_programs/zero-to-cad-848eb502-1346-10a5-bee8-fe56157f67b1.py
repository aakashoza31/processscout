import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 6.0
SPACER_HEIGHT = 20.0
SPACER_WIDTH = 30.0
SPACER_DEPTH = 30.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 12.0
HOLE_SPACING = 40.0
CHAMFER = 0.8
FILLET_RADIUS = 2.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 15.0

base = s3d.box("base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
spacer = s3d.at(s3d.box("spacer", SPACER_WIDTH, SPACER_DEPTH, SPACER_HEIGHT), z=BASE_THICKNESS)
overlap = 0.5
rib = s3d.box("rib", RIB_THICKNESS + overlap, RIB_WIDTH, RIB_HEIGHT)
ribs = [
    s3d.at(rib, x=BASE_WIDTH / 2 + RIB_THICKNESS / 2 - overlap / 2, z=BASE_THICKNESS - overlap),
    s3d.at(s3d.copy(rib), x=-BASE_WIDTH / 2 - RIB_THICKNESS / 2 + overlap / 2, z=BASE_THICKNESS - overlap),
    s3d.at(s3d.box("rib_y", RIB_WIDTH, RIB_THICKNESS + overlap, RIB_HEIGHT), y=BASE_LENGTH / 2 + RIB_THICKNESS / 2 - overlap / 2, z=BASE_THICKNESS - overlap),
    s3d.at(s3d.box("rib_y", RIB_WIDTH, RIB_THICKNESS + overlap, RIB_HEIGHT), y=-BASE_LENGTH / 2 - RIB_THICKNESS / 2 + overlap / 2, z=BASE_THICKNESS - overlap),
]
s3d.join(base, spacer, ribs)
s3d.chamfer(base, CHAMFER, angle=30)
