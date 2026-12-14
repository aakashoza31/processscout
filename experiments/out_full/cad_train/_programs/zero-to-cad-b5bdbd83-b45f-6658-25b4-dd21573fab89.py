import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 5
CENTRAL_SLOT_DEPTH = 20
CENTRAL_SLOT_BASE_WIDTH = 14
CENTRAL_SLOT_TOP_WIDTH = 8
NUMBER_KEYWAYS = 8
KEYWAY_WIDTH = 4
KEYWAY_DEPTH = 12
KEYWAY_CHAMFER = 0.2
RIB_WIDTH = 3
RIB_LENGTH = 30
RIB_HEIGHT = 1

plate = s3d.cylinder("Plate", OUTER_DIAMETER, THICKNESS)
keyway_frames = s3d.ring(NUMBER_KEYWAYS, OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2)
keyways = s3d.at(s3d.box("Keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, THICKNESS + 2), z=-1, on=keyway_frames)
s3d.cut(plate, keyways)
slot_profile = s3d.poly([(-CENTRAL_SLOT_BASE_WIDTH / 2, 0), (CENTRAL_SLOT_BASE_WIDTH / 2, 0), (CENTRAL_SLOT_TOP_WIDTH / 2, CENTRAL_SLOT_DEPTH), (-CENTRAL_SLOT_TOP_WIDTH / 2, CENTRAL_SLOT_DEPTH)])
slot = s3d.extrude("Central slot cutter", slot_profile, THICKNESS)
s3d.cut(plate, slot)
rib_overlap = 0.01
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT + rib_overlap), z=THICKNESS - rib_overlap, on=s3d.ring(6, OUTER_DIAMETER / 4))
s3d.join(plate, ribs)
s3d.chamfer(plate, KEYWAY_CHAMFER, edges="side")