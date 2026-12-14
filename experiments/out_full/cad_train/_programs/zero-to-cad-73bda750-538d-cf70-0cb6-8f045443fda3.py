import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 24.0
THICKNESS = 4.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
BEVEL = 0.6
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_RADIUS = (OUTER_DIAMETER / 2) - 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_COUNT = 6

plate = s3d.extrude("Part", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 0.1)
s3d.cut(plate, slot_tool)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_RADIUS))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_HEIGHT / 2))
s3d.join(plate, ribs)
s3d.chamfer(plate, BEVEL)