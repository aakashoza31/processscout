import sand3d as s3d

OUTER_RADIUS = 29.21
INNER_RADIUS = 26.67
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
HEIGHT = 33.02
BOTTOM_THICKNESS = 2.54
TAB_HALF_WIDTH = 1.5875
TAB_WIDTH = 2.0 * TAB_HALF_WIDTH
TAB_RADIAL_DEPTH = 5.08
TAB_HEIGHT = 3.175
SLOT_HALF_WIDTH = 0.508
SLOT_WIDTH = 2.0 * SLOT_HALF_WIDTH
SLOT_BOTTOM = 17.78
SLOT_HEIGHT = HEIGHT - SLOT_BOTTOM
SLOT_RADIAL_DEPTH = WALL_THICKNESS + 2.0
TRIANGLE_X0 = -27.178
TRIANGLE_X1 = -24.13
TRIANGLE_Z0 = 34.163
TRIANGLE_Z1 = 36.195

cup = s3d.cylinder("cup", 2.0 * OUTER_RADIUS, HEIGHT)
s3d.hole(cup, 2.0 * INNER_RADIUS, depth=HEIGHT - BOTTOM_THICKNESS, on=(0, 0, HEIGHT))
# tab starts at the outer rim and rises above it
tab = s3d.box("rim tab", TAB_WIDTH, TAB_RADIAL_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, y=OUTER_RADIUS - TAB_RADIAL_DEPTH / 2.0, z=HEIGHT)
s3d.join(cup, tab)
# Two narrow cuts in the positive-y wall, with cutters placed once relative to the wall side.
slot_tool = s3d.box("slot tool", SLOT_WIDTH, SLOT_RADIAL_DEPTH, SLOT_HEIGHT)
slot_tool = s3d.at(slot_tool, y=OUTER_RADIUS - SLOT_RADIAL_DEPTH / 2.0 + 0.5, z=SLOT_BOTTOM)
s3d.cut(cup, s3d.at(s3d.copy(slot_tool), x=TAB_HALF_WIDTH + SLOT_HALF_WIDTH), s3d.at(slot_tool, x=-(TAB_HALF_WIDTH + SLOT_HALF_WIDTH)))
# Angular notch in the upper left rim, described as a triangular profile extruded through the wall.
relief_profile = s3d.poly([(TRIANGLE_X0, TRIANGLE_Z0), (TRIANGLE_X1, TRIANGLE_Z0), (TRIANGLE_X1, TRIANGLE_Z1)])
relief = s3d.extrude("rim relief", relief_profile, WALL_THICKNESS + 2.0)
relief = s3d.at(relief, y=-OUTER_RADIUS-1.0)
relief = s3d.transform(relief, rz=90)
s3d.cut(cup, relief)