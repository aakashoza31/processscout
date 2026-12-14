import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
BORE_DIAMETER = 30.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 6.5
HOLE_COUNT = 10
HOLE_CIRCLE_RADIUS = 45.0
OUTER_CHAMFER = 1.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_LENGTH = 12.0
RIB_COUNT = 6
RIB_RADIUS = (BORE_DIAMETER / 2) + 10.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, BORE_DIAMETER)
slot_tool = s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS * 3)
for angle in (0, 120, 240):
    s3d.cut(plate, s3d.at(s3d.copy(slot_tool), z=-PLATE_THICKNESS, rz=angle))
s3d.delete(slot_tool)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, RIB_RADIUS), z=PLATE_THICKNESS)
s3d.join(plate, ribs)