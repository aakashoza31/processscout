import sand3d as s3d
OUTER_RADIUS = 6.0
TUBE_RADIUS = 4.6
BASE_HEIGHT = 4.0
TUBE_HEIGHT = 20.0
TOTAL_HEIGHT = BASE_HEIGHT + TUBE_HEIGHT
BORE_RADIUS = 4.0
SLOT_HALF_LENGTH = 3.35
SLOT_RADIUS = 0.75
SLOT_LOWER_CENTER = 3.75
SLOT_UPPER_CENTER = 9.05
SLOT_WIDTH = 2.0 * SLOT_RADIUS
SEGMENTS = 96
BOOLEAN_OVERLAP = 0.2
base = s3d.cylinder("base", 2.0 * OUTER_RADIUS, BASE_HEIGHT)
tube = s3d.at(s3d.tube("tube", 2.0 * TUBE_RADIUS, 2.0 * BORE_RADIUS, TUBE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, tube)
slot_profile = s3d.slot(2.0 * SLOT_HALF_LENGTH + SLOT_WIDTH, SLOT_WIDTH)
lower_cutter = s3d.at(s3d.extrude("lower_slot", slot_profile, 2.0 * OUTER_RADIUS + 2.0 * BOOLEAN_OVERLAP), x=0, y=OUTER_RADIUS / 2.0, z=SLOT_LOWER_CENTER, rx=90)
upper_cutter = s3d.at(s3d.extrude("upper_slot", slot_profile, 2.0 * OUTER_RADIUS + 2.0 * BOOLEAN_OVERLAP), x=0, y=-OUTER_RADIUS / 2.0, z=SLOT_UPPER_CENTER, rx=90)
s3d.cut(base, lower_cutter, upper_cutter)
