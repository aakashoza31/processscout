import sand3d as s3d
OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 8.4
HOLE_SPACING = 50.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
TAB_WIDTH = 12.0
TAB_LENGTH = 20.0
TAB_THICKNESS = 4.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
base = s3d.at(s3d.cylinder("BaseFlange", OUTER_DIAMETER, FLANGE_THICKNESS), z=2)
slot = s3d.at(s3d.box("SlotUnion", SLOT_WIDTH, SLOT_LENGTH, FLANGE_THICKNESS), z=2)
s3d.join(base, slot)
s3d.fillet(base, FILLET_RADIUS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=2)
s3d.join(base, boss)
tab_frames = [s3d.Frame((OUTER_DIAMETER / 2 - TAB_WIDTH / 2, 0, 0)), s3d.Frame((-OUTER_DIAMETER / 2 + TAB_WIDTH / 2, 0, 0)), s3d.Frame((0, OUTER_DIAMETER / 2 - TAB_WIDTH / 2, 0)), s3d.Frame((0, -OUTER_DIAMETER / 2 + TAB_WIDTH / 2, 0))]
tabs = s3d.at(s3d.box("MountingTab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), on=tab_frames, z=6)
s3d.join(base, tabs)
ribs = s3d.at(s3d.box("BottomRib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(5, 5, RIB_SPACING, RIB_SPACING), z=0)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])