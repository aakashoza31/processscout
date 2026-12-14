import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CHAMFER_DIST = 2.0
HOLE_DIA = 5.0
HOLE_DEPTH = PLATE_THICKNESS - 1.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 3.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 4.0
FILLET_SMALL = 0.5

base = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
s3d.hole(base, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=base.face("bottom")))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(1, 3, 0, PLATE_WIDTH / 3), z=PLATE_THICKNESS)
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.hole(boss, BOSS_DIA / 4, depth=BOSS_HEIGHT)
s3d.join(base, boss)