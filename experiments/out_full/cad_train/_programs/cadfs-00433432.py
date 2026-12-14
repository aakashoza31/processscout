import sand3d as s3d
OUTER_RADIUS = 11.0
PLATE_THICKNESS = 0.3
HOLE_DIAMETER = 3.5
SLOT_COUNT = 100
SLOT_INNER_RADIUS = 8.636
SLOT_OUTER_RADIUS = 10.541
SLOT_WIDTH = 2.0 * 0.138
plate = s3d.cylinder("Perforated plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
slot_profile = s3d.slot(SLOT_OUTER_RADIUS - SLOT_INNER_RADIUS + SLOT_WIDTH, SLOT_WIDTH)
slots = s3d.at(s3d.extrude("radial slot cutter", slot_profile, PLATE_THICKNESS), on=s3d.ring(SLOT_COUNT, (SLOT_INNER_RADIUS + SLOT_OUTER_RADIUS) / 2))
s3d.cut(plate, slots)
