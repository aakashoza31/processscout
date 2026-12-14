import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
CORNER_RADIUS = 4.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 15.0
NUM_ROWS = 3
HOLES_PER_ROW = 4
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 25.0

panel = s3d.extrude("base_panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=CORNER_RADIUS), PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_SIZE, edges="top bottom")
boss = s3d.at(s3d.cylinder("central_boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLES_PER_ROW, NUM_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, stagger=True))
slots = s3d.at(s3d.extrude("mounting_slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PANEL_THICKNESS + 2.0), on=s3d.grid(2, 1, SLOT_SPACING).move(x=-PANEL_WIDTH / 2 + 15 + SLOT_SPACING / 2))
s3d.cut(panel, slots)