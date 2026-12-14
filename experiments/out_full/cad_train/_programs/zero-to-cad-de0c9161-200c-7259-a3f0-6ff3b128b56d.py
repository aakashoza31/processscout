import sand3d as s3d
KNOB_WIDTH = 70.0
KNOB_HEIGHT = 30.0
BASE_THICKNESS = 10.0
CHAMFER_SIZE = 0.2
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_THICKNESS = BASE_THICKNESS
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
THROUGH_HOLE_DIAMETER = 6.0
base = s3d.at(s3d.box("Knob", KNOB_WIDTH, BASE_THICKNESS, KNOB_HEIGHT), x=5, y=-4)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
front = s3d.Frame((5, 1, 15), (0, 1, 0), (0, 0, 1))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=front)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=5, y=1, z=15, rx=-90)
s3d.join(base, boss)
s3d.hole(base, THROUGH_HOLE_DIAMETER, on=s3d.Frame((5, 9, 15), (0, 1, 0), (0, 0, 1)))
tab = s3d.at(s3d.box("Tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=-35, y=-4, z=19.5)
s3d.join(base, tab)