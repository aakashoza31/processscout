import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 12.0
FILLET_RADIUS = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_MARGIN = 2.0
RIB_COUNT = 8
HOLE_DIA = 4.0
HOLE_OFFSET_RADIUS = 20.0
BOTTOM_SLOT_WIDTH = 12.0
BOTTOM_SLOT_LENGTH = 30.0
BOTTOM_SLOT_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_HEIGHT)
s3d.soften(base, FILLET_RADIUS, angle=30)
ribs = s3d.at(
    s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS),
    on=s3d.ring(RIB_COUNT, BASE_RADIUS - RIB_MARGIN - RIB_WIDTH / 2),
    z=BASE_HEIGHT,
)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIA, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
s3d.pocket(base, s3d.rect(BOTTOM_SLOT_LENGTH, BOTTOM_SLOT_WIDTH), depth=BOTTOM_SLOT_DEPTH, on=base.face("bottom"))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom", angle=30)