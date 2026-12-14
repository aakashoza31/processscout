import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 40.0
PANEL_THICKNESS = 5.0
MARGIN = 10.0
BOLT_HOLE_DIAMETER = 8.0
FILLET_RADIUS = 3.0
RIB_WIDTH = 8.0
RIB_DEPTH = PANEL_THICKNESS / 2.0
BOSS_DIAMETER = 20.0
SPACING = (PANEL_WIDTH - 2 * MARGIN) / 6.0
RIB_LENGTH = PANEL_HEIGHT - 2 * MARGIN
CLEARANCE = PANEL_THICKNESS
BOSS_DEPTH = PANEL_THICKNESS / 2.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=FILLET_RADIUS), PANEL_THICKNESS)
# The source plate is centred vertically; place its bottom at z=0.
panel = s3d.at(panel, z=PANEL_THICKNESS / 2.0)
pocket_depth = RIB_DEPTH + CLEARANCE
pocket_z = PANEL_THICKNESS / 2.0 - RIB_DEPTH / 2.0
pockets = s3d.at(s3d.box("RibPocket", RIB_WIDTH, RIB_LENGTH, pocket_depth), on=s3d.grid(2, 1, PANEL_WIDTH - 2 * MARGIN - RIB_WIDTH).move(y=0, z=pocket_z))
panel = s3d.cut(panel, pockets)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_DEPTH), z=0)
panel = s3d.join(panel, boss)
hole_depth = PANEL_THICKNESS + BOSS_DEPTH + CLEARANCE
hole_z = BOSS_DEPTH / 2.0
holes = s3d.at(s3d.cylinder("BoltHoleTool", BOLT_HOLE_DIAMETER, hole_depth), on=s3d.grid(7, 1, SPACING).move(y=0, z=hole_z))
panel = s3d.cut(panel, holes)