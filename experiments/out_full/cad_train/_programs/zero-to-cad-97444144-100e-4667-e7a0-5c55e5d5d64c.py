import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 3.0
SLOT_SPACING = 12.0
SLOT_COUNT = 5
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 10, PANEL_HEIGHT - 10))
ribs = s3d.at(s3d.box("underside rib pocket", RIB_WIDTH, PANEL_HEIGHT - 10, RIB_HEIGHT), on=s3d.grid(int(PANEL_WIDTH // RIB_SPACING), 1, RIB_SPACING), z=0)
s3d.cut(panel, ribs)
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, PANEL_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT + 2), on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING))
s3d.cut(panel, slots)
s3d.chamfer(panel, CHAMFER_SIZE, angle=30)