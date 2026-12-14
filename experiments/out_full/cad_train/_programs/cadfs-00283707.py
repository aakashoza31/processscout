import sand3d as s3d

HALF_WIDTH = 58.547
PLATE_THICKNESS = 6.35
SLOT_INNER_X = 5.9944
SLOT_OUTER_X = 39.0144
SLOT_HALF_HEIGHT = 33.274
HOLE_X = 22.5044
HOLE_Y = 47.625
HOLE_RADIUS = 1.6002
CORNER_RADIUS = 2.54

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_WIDTH, PLATE_THICKNESS)
slot_width = SLOT_OUTER_X - SLOT_INNER_X
slot_height = 2 * SLOT_HALF_HEIGHT
slot_center = (SLOT_OUTER_X + SLOT_INNER_X) / 2
slot_profile = s3d.rect(slot_width, slot_height, r=CORNER_RADIUS)
slots = s3d.extrude("Slots", slot_profile, PLATE_THICKNESS)
slots = s3d.at(slots, x=slot_center, z=0)
slot_pair = [slots, s3d.transform(s3d.copy(slots), mirror="x")]
s3d.cut(plate, slot_pair)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))