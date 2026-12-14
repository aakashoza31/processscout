import sand3d as s3d

OUTER_RADIUS = 11.0
PLATE_THICKNESS = 2.0
HUB_RADIUS = 4.0
HUB_HEIGHT = 6.0
SLOT_INNER_RADIUS = 6.0
SLOT_OUTER_RADIUS = 10.0
SLOT_COUNT = 32
SLOT_HALF_ANGLE = 2.8125
HOLE_END_CENTER = 1.25
HOLE_RADIUS = 1.5

plate = s3d.at(s3d.cylinder("plate", 2 * OUTER_RADIUS, PLATE_THICKNESS), z=2)
slot_width = 2 * SLOT_OUTER_RADIUS * SLOT_HALF_ANGLE * 3.14 / 180
slot = s3d.extrude("slot", s3d.rect(SLOT_OUTER_RADIUS - SLOT_INNER_RADIUS, slot_width), PLATE_THICKNESS + 2)
slots = s3d.at(slot, x=(SLOT_INNER_RADIUS + SLOT_OUTER_RADIUS) / 2, z=1, on=s3d.ring(SLOT_COUNT, 0))
s3d.cut(plate, slots)
hub = s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT)
s3d.join(plate, hub)
opening = s3d.extrude("opening", s3d.slot(2 * HOLE_END_CENTER + 2 * HOLE_RADIUS, 2 * HOLE_RADIUS), 10)
opening = s3d.at(opening, z=-2)
s3d.cut(plate, opening)