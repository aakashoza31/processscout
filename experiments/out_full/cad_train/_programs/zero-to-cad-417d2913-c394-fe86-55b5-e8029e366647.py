import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 20.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = THICKNESS - 4.0
CHAMFER_DISTANCE = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_COUNT = 4
RELIEF_SLOT_WIDTH = 6.0
RELIEF_SLOT_LENGTH = 10.0
RELIEF_SLOT_DEPTH = THICKNESS - 2.0

plate = s3d.cylinder("base", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=plate.face("bottom"))
s3d.chamfer(plate, CHAMFER_DISTANCE)
rib_length = (OUTER_DIAMETER - INNER_DIAMETER) / 2
rib_center_radius = (OUTER_DIAMETER + INNER_DIAMETER) / 4
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), z=THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(plate, ribs)
slot_center_radius = OUTER_DIAMETER / 2 - RELIEF_SLOT_WIDTH / 2
slot = s3d.at(s3d.box("relief slot", RELIEF_SLOT_WIDTH, RELIEF_SLOT_LENGTH, RELIEF_SLOT_DEPTH + CHAMFER_DISTANCE), z=-3)
slots = s3d.at(slot, on=s3d.ring(4, slot_center_radius))
s3d.cut(plate, slots)