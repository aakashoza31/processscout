import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 10.0
TAB_WIDTH = 12.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 4.0
KNURL_COUNT = 12
KNURL_WIDTH = 2.0
KNURL_DEPTH = 2.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_OFFSET = 20.0

base = s3d.cylinder("knob", 2 * OUTER_RADIUS, KNOB_HEIGHT)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, KNOB_HEIGHT, KNOB_HEIGHT), z=0)
s3d.join(base, tab)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, shaft)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH + FILLET_RADIUS), z=KNOB_HEIGHT + SHAFT_HEIGHT - SLOT_DEPTH)
s3d.cut(base, slot)
s3d.hole(base, 2 * MOUNT_HOLE_RADIUS, on=(MOUNT_HOLE_OFFSET, 0))
knurl_cutter = s3d.box("knurl cutter", KNURL_WIDTH, KNURL_DEPTH, KNURL_DEPTH + FILLET_RADIUS)
knurl_cutter = s3d.at(knurl_cutter, z=KNOB_HEIGHT - KNURL_DEPTH)
knurl_cutters = s3d.at(knurl_cutter, on=s3d.ring(KNURL_COUNT, OUTER_RADIUS))
s3d.cut(base, knurl_cutters)