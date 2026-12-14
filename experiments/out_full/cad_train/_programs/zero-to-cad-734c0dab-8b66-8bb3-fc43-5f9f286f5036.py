import sand3d as s3d

OUTER_SIZE = 80.0
WALL_THICKNESS = 5.0
BASE_THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 5.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 15.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_WIDTH = 4.0
VENT_SPACING = 10.0

INNER_SIZE = OUTER_SIZE - 2 * WALL_THICKNESS
RIB_INNER_SIZE = OUTER_SIZE - 2 * RIB_WIDTH

base = s3d.extrude("base", s3d.rect(OUTER_SIZE, OUTER_SIZE), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.pocket(base, s3d.rect(INNER_SIZE, INNER_SIZE), depth=BASE_THICKNESS)

rib = s3d.extrude("rib", s3d.rect(OUTER_SIZE, OUTER_SIZE, r=FILLET_RADIUS), RIB_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
rib_opening = s3d.extrude("rib opening", s3d.rect(RIB_INNER_SIZE, RIB_INNER_SIZE, r=FILLET_RADIUS), RIB_HEIGHT + 2, on=s3d.Frame((0, 0, BASE_THICKNESS - 1)))
s3d.cut(rib, rib_opening)
s3d.join(base, rib)