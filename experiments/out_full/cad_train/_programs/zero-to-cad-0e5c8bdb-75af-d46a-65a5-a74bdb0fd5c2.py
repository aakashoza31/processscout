import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 20.0
THICKNESS = 8.0
CHAMFER_DIST = 3.0
BOSS_DIA = 12.0
BOSS_H = 6.0
COUNTERBORE_DIA = 20.0
COUNTERBORE_DEPTH = 4.0
KEY_W = 4.0
KEY_D = 6.0
KEY_LEN = 40.0
MOUNT_HOLE_DIA = 5.0

base = s3d.extrude("L bracket", s3d.poly([
    (0, 0),
    (LEG_LENGTH - CHAMFER_DIST, 0),
    (LEG_LENGTH, CHAMFER_DIST),
    (LEG_LENGTH, LEG_WIDTH - CHAMFER_DIST),
    (LEG_LENGTH - CHAMFER_DIST, LEG_WIDTH),
    (LEG_WIDTH, LEG_WIDTH),
    (LEG_WIDTH, LEG_LENGTH - CHAMFER_DIST),
    (LEG_WIDTH - CHAMFER_DIST, LEG_LENGTH),
    (CHAMFER_DIST, LEG_LENGTH),
    (0, LEG_LENGTH - CHAMFER_DIST),
]), THICKNESS, on=s3d.Frame((-LEG_LENGTH / 2, -LEG_LENGTH / 2, 0)))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_H), x=LEG_WIDTH - LEG_LENGTH / 2, y=LEG_WIDTH - LEG_LENGTH / 2)
s3d.join(base, boss)
holes = s3d.grid(2, 1, 20).move(x=LEG_LENGTH / 2 - 20, y=LEG_WIDTH / 2 - LEG_LENGTH / 2)
holes_y = s3d.grid(2, 1, 20).turn(rz=90).move(x=LEG_WIDTH / 2 - LEG_LENGTH / 2, y=LEG_LENGTH / 2 - 20)
s3d.hole(base, MOUNT_HOLE_DIA, on=holes)
s3d.hole(base, MOUNT_HOLE_DIA, on=holes_y)