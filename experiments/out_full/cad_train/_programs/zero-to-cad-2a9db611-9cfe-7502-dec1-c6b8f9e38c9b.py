import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 6.0
CHANNEL_WIDTH = 30.0
CHANNEL_DEPTH = 10.0
CHANNEL_OFFSET_Y = 12.0
CHAMFER_DISTANCE = 1.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 4
SLOT_SPACING = 15.0
SLOT_OFFSET_Y = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
channel = s3d.at(s3d.box("Channel cutter", CHANNEL_WIDTH, CHANNEL_DEPTH, PLATE_THICKNESS * 0.6), y=CHANNEL_OFFSET_Y, z=PLATE_THICKNESS * 0.4)
s3d.cut(plate, channel)
slots = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS * 2), on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING).move(y=SLOT_OFFSET_Y), z=-PLATE_THICKNESS / 2)
s3d.cut(plate, slots)
plate_area = PLATE_WIDTH * PLATE_DEPTH - 2 * CHAMFER_DISTANCE ** 2
slot_area = SLOT_WIDTH * SLOT_LENGTH * SLOT_COUNT
rib_origin_y = -(slot_area * SLOT_OFFSET_Y) / (plate_area - slot_area)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(4, 3, RIB_SPACING, RIB_SPACING).move(y=rib_origin_y), z=-RIB_HEIGHT)
s3d.join(plate, ribs)