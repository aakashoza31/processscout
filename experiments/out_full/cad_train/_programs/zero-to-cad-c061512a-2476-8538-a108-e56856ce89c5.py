import sand3d as s3d
PANEL_WIDTH = 100
PANEL_HEIGHT = 60
PANEL_THICKNESS = 5
MARGIN = 5
SLOT_LENGTH = 30
SLOT_WIDTH = 6
SLOT_FILLET = 1
HOLE_DIAMETER = 3
HOLE_SPACING = 10
NUM_HOLES = 4
BOSS_DIAMETER = 15
BOSS_HEIGHT = 4
EDGE_CHAMFER = 0.5
SLOT_SPACING = (PANEL_WIDTH - 2 * MARGIN - SLOT_WIDTH) / 10
HOLE_X = -PANEL_WIDTH / 2 + MARGIN / 2
panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
slot_frames = s3d.grid(11, 1, SLOT_SPACING).move(x=-PANEL_WIDTH/2 + MARGIN + SLOT_WIDTH/2)
slot_core = s3d.at(s3d.extrude("SlotCore", s3d.rect(SLOT_LENGTH - 2 * SLOT_FILLET, SLOT_WIDTH), PANEL_THICKNESS + 2), z=-1)
s3d.cut(panel, s3d.at(slot_core, on=slot_frames))
ends = s3d.at(s3d.cylinder("SlotEnd", 2 * SLOT_FILLET, PANEL_THICKNESS + 2), z=-1)
s3d.cut(panel, s3d.at(s3d.copy(ends), on=slot_frames.move(x=-(SLOT_LENGTH/2-SLOT_FILLET))), s3d.at(ends, on=slot_frames.move(x=SLOT_LENGTH/2-SLOT_FILLET)))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING).move(x=HOLE_X, y=-PANEL_HEIGHT/2 + MARGIN))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss)
s3d.chamfer(panel, EDGE_CHAMFER, edges="side")