import sand3d as s3d

OUTER_DIA = 80.0
THICKNESS = 8.0
CENTRAL_HOLE_DIA = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_RADIUS = 30.0
EDGE_CHAMFER = 1.0
POCKET_WIDTH = 8.0
POCKET_OFFSET = (CENTRAL_HOLE_DIA / 2) + 5.0
POCKET_DEPTH = 0.5
BOSS_DIA = 30.0
BOSS_HEIGHT = 0.8

plate = s3d.cylinder("Plate", OUTER_DIA, THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_RADIUS, start=0))
s3d.chamfer(plate, EDGE_CHAMFER, angle=30)
pockets = s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_WIDTH), POCKET_DEPTH), on=s3d.ring(4, POCKET_OFFSET), z=THICKNESS-POCKET_DEPTH, rz=45)
s3d.cut(plate, pockets)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=THICKNESS)
s3d.join(plate, boss)
