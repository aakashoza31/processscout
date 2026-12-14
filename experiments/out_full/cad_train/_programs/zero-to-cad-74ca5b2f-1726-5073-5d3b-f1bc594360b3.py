import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 4.0
CORNER_HOLE_DIA = 5.0
CORNER_HOLE_OFFSET = 8.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
CHAMFER_DIST = 2.0
FILLET_RAD = 0.8

base = s3d.box("BasePlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=45)
s3d.hole(base, CORNER_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("CentralBoss", BOSS_DIA, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(boss, FILLET_RAD, edges="all")
s3d.join(base, boss)

rib_y = s3d.at(s3d.box("X_Rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=-PLATE_WIDTH / 2 + CORNER_HOLE_OFFSET, z=-RIB_HEIGHT)
ribs_y = s3d.at(s3d.box("X_Rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=-PLATE_WIDTH / 2 + CORNER_HOLE_OFFSET + RIB_SPACING))
ribs_y = s3d.at(ribs_y, z=-RIB_HEIGHT)
ribs_x = s3d.at(s3d.box("Y_Rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING).move(x=-PLATE_LENGTH / 2 + CORNER_HOLE_OFFSET + RIB_SPACING))
ribs_x = s3d.at(ribs_x, z=-RIB_HEIGHT)
s3d.join(base, rib_y, ribs_y, ribs_x)