import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 2.0
RIM_CHAMFER = 0.8
INNER_HOLE_DIA = 20.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 8
SLOT_RADIUS_OFFSET = 30.0
RIB_COUNT = 6
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 1.0
RIB_RADIUS_OFFSET = INNER_HOLE_DIA / 2 + 5.0

plate = s3d.cylinder("Plate", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, INNER_HOLE_DIA)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=RIM_CHAMFER), THICKNESS * 1.2)
slot = s3d.at(slot, z=-THICKNESS * 0.1)
s3d.cut(plate, s3d.at(slot, on=s3d.ring(SLOT_COUNT, SLOT_RADIUS_OFFSET)))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=RIM_CHAMFER), RIB_THICKNESS)
rib = s3d.at(rib, z=THICKNESS - THICKNESS * 0.01)
rib = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_RADIUS_OFFSET))
s3d.join(plate, rib)