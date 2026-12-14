import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 50.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_COUNT = 5
SLOT_WIDTH = 30.0
SLOT_LENGTH = 8.0
HOLE_DIA = 4.0
HOLE_MARGIN = 5.0
CHAMFER = 0.8

rib_spacing = (BASE_WIDTH - RIB_WIDTH) / (RIB_COUNT - 1)
rib_x = [-BASE_WIDTH / 2 + RIB_WIDTH / 2, -BASE_WIDTH / 2 + RIB_WIDTH / 2 + rib_spacing, -BASE_WIDTH / 2 + RIB_WIDTH / 2 + 2 * rib_spacing, -BASE_WIDTH / 2 + RIB_WIDTH / 2 + 3 * rib_spacing, -BASE_WIDTH / 2 + RIB_WIDTH / 2 + 4 * rib_spacing]
base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER), BASE_THICKNESS)
ribs = [s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, BASE_LENGTH, chamfer=CHAMFER), RIB_HEIGHT), x=x, z=BASE_THICKNESS) for x in rib_x]
s3d.join(base, ribs)
s3d.cut(base, s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, RIB_HEIGHT), z=BASE_THICKNESS))
hole_x = BASE_WIDTH / 2 - HOLE_MARGIN
hole_y = BASE_LENGTH / 2 - HOLE_MARGIN
s3d.hole(base, HOLE_DIA, depth=BASE_THICKNESS + RIB_HEIGHT, on=[(-hole_x, -hole_y), (hole_x, -hole_y), (-hole_x, hole_y), (hole_x, hole_y)])