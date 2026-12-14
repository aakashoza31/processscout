import sand3d as s3d

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
TAB_WIDTH = 10.0
TAB_LENGTH = 20.0
BOSS_HEX_FLAT_TO_FLAT = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_PITCH_RADIUS = FLANGE_DIAMETER / 2 - 12.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 5.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0

base = s3d.extrude("Flange", s3d.circle(FLANGE_DIAMETER), FLANGE_THICKNESS)
tabs = [
    s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, FLANGE_THICKNESS), x=FLANGE_DIAMETER / 2),
    s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, FLANGE_THICKNESS), x=-FLANGE_DIAMETER / 2),
    s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, FLANGE_THICKNESS), y=FLANGE_DIAMETER / 2),
    s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, FLANGE_THICKNESS), y=-FLANGE_DIAMETER / 2),
]
s3d.join(base, tabs)
boss = s3d.extrude("Hex boss", s3d.polygon(6, 2 * BOSS_HEX_FLAT_TO_FLAT / 3**0.5), BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(8, HOLE_PITCH_RADIUS))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("bottom"))