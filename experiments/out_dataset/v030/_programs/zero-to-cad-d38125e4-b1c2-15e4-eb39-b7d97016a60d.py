import sand3d as s3d
OUTER_DIAMETER = 80.0
HEIGHT = 15.0
WALL_THICKNESS = 4.0
CENTRAL_BORE_DIAMETER = 30.0
CHAMFER_DISTANCE = 1.0
LATCH_TAB_WIDTH = 15.0
LATCH_TAB_HEIGHT = 8.0
LATCH_TAB_DEPTH = 6.0
LATCH_SLOT_HEIGHT_RATIO = 0.6
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
FLEX_POCKET_WIDTH = 10.0
FLEX_POCKET_DEPTH = 2.0
FLEX_POCKET_HEIGHT = 6.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
slot_height = HEIGHT * LATCH_SLOT_HEIGHT_RATIO
cutter_clearance = WALL_THICKNESS + 0.5
base = s3d.cylinder("base", OUTER_DIAMETER, HEIGHT)
s3d.hole(base, CENTRAL_BORE_DIAMETER)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=30)
slot = s3d.at(s3d.box("latch slot", LATCH_TAB_WIDTH, slot_height, cutter_clearance), x=outer_radius, z=HEIGHT - cutter_clearance / 2 + 0.1)
s3d.cut(base, slot)
tab_bottom = HEIGHT - LATCH_TAB_HEIGHT
tab_center_z = tab_bottom + LATCH_TAB_HEIGHT
# Box begins at zero; position its centre at the source box centre.
tab = s3d.at(s3d.box("latch tab", LATCH_TAB_WIDTH, LATCH_TAB_HEIGHT, LATCH_TAB_DEPTH), x=outer_radius + LATCH_TAB_DEPTH / 2, z=tab_center_z - LATCH_TAB_DEPTH / 2)
s3d.join(base, tab)
rib_bottom = HEIGHT - RIB_HEIGHT
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), x=inner_radius - RIB_THICKNESS / 2, z=rib_bottom + RIB_HEIGHT - RIB_THICKNESS / 2)
s3d.join(base, rib)
pocket_x = inner_radius - RIB_THICKNESS - FLEX_POCKET_DEPTH / 2
pocket = s3d.at(s3d.box("flex pocket", FLEX_POCKET_DEPTH, FLEX_POCKET_WIDTH, FLEX_POCKET_HEIGHT), x=pocket_x, z=HEIGHT / 2 - FLEX_POCKET_HEIGHT / 2)
s3d.cut(base, pocket)