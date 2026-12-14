import sand3d as s3d

LENGTH = 70.0
WIDTH = 40.0
THICKNESS = 8.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
HOLE_DIA = 6.0
HOLE_SPACING = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
POCKET_DEPTH = 5.0
POCKET_MARGIN = 5.0

plate = s3d.extrude("BasePlate", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=THICKNESS)
s3d.chamfer(boss, CHAMFER_DIST, edges="top")
s3d.join(plate, boss)
s3d.pocket(plate, s3d.rect(LENGTH - 2 * POCKET_MARGIN, WIDTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=plate.face("bottom"))