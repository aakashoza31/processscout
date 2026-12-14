import sand3d as s3d
OUTER_RADIUS = 40.0
THICKNESS = 5.0
FILLET_RADIUS = 1.0
HOLE_RADIUS = 3.0
SLOT_WIDTH = 20.0
SLOT_DEPTH = 5.0
SLOT_CUT_DEPTH = 2.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 3.0
base = s3d.cylinder("disk", 2 * OUTER_RADIUS, THICKNESS)
s3d.fillet(base, FILLET_RADIUS)
base = s3d.at(base, x=-TAB_THICKNESS / 4, z=TAB_HEIGHT / 2 - THICKNESS / 2)
s3d.hole(base, 2 * HOLE_RADIUS)
slot = s3d.at(s3d.box("slot tool", SLOT_WIDTH, SLOT_DEPTH, SLOT_CUT_DEPTH + FILLET_RADIUS), x=-TAB_THICKNESS / 4, z=TAB_HEIGHT / 2 - THICKNESS / 2 + FILLET_RADIUS)
s3d.cut(base, slot)
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=OUTER_RADIUS - TAB_THICKNESS / 4, z=0)
s3d.join(base, tab)