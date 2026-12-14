import sand3d as s3d

DIAMETER = 80
PLATE_HEIGHT = 6
HUB_DIAMETER = 32
HUB_HEIGHT = 6
BORE_DIAMETER = 20
SLOT_WIDTH = 7
SLOT_LENGTH = 34
SLOT_INNER_RADIUS = 17

plate = s3d.cylinder("flange", DIAMETER, PLATE_HEIGHT)
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT), z=PLATE_HEIGHT)
s3d.join(plate, hub)
s3d.hole(plate, BORE_DIAMETER)
slot_tool = s3d.at(s3d.box("radial_slot", SLOT_LENGTH, SLOT_WIDTH, PLATE_HEIGHT), x=SLOT_INNER_RADIUS + SLOT_LENGTH / 2)
slots = s3d.at(slot_tool, on=s3d.ring(3, 0))
s3d.cut(plate, slots)