import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
OUTER_FILLET_RADIUS = 4.0
CUTOUT_WIDTH = 30.0
CUTOUT_HEIGHT = 20.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 12.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
PATTERN_RADIUS = 20.0
BLIND_HOLE_COUNT = 6
RIB_WIDTH = 10.0
RIB_SPACING = 15.0
RIB_DEPTH = 2.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=OUTER_FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)
s3d.cutout if False else None
s3d.pocket(plate, s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), depth=PLATE_THICKNESS)
slot_center_x = -PLATE_WIDTH / 2 + SLOT_OFFSET
slot = s3d.slot(SLOT_LENGTH, SLOT_WIDTH) if hasattr(s3d, "slot") else s3d.slot(SLOT_LENGTH, SLOT_WIDTH)
s3d.pocket(plate, slot, depth=PLATE_THICKNESS, on=s3d.Frame((slot_center_x, 0, PLATE_THICKNESS)))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(BLIND_HOLE_COUNT, PATTERN_RADIUS))
rib_count = int((PLATE_WIDTH - 2 * OUTER_FILLET_RADIUS) // RIB_SPACING)
ribs = s3d.extrude("Rib groove tool", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_DEPTH)
ribs = s3d.at(ribs, z=PLATE_THICKNESS - RIB_DEPTH)
s3d.cut(plate, s3d.at(ribs, on=s3d.grid(rib_count, 1, RIB_SPACING)))