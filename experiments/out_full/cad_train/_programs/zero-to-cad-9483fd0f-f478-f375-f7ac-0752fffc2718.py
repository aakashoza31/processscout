import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
SLOT_LENGTH = PLATE_LENGTH * 0.8
SLOT_WIDTH = 12.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = PLATE_THICKNESS - 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 1, both=True)
s3d.cut(plate, s3d.at(slot, z=PLATE_THICKNESS / 2))
rib_x = PLATE_WIDTH / 2 - RIB_WIDTH / 2
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT), x=rib_x, z=PLATE_THICKNESS)
ribs = [ribs, s3d.transform(s3d.copy(ribs), mirror="x")]
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")