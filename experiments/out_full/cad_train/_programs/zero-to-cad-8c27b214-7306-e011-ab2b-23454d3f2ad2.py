import sand3d as s3d

LEG_A = 60.0
LEG_B = 80.0
LEG_WIDTH = 12.0
THICKNESS = 10.0
EDGE_CLEARANCE = 2.0
MOUNT_HOLE_DIA = 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
PILOT_HOLE_DIA = 3.0
CHAMFER_DIST = 0.8
BOSS_OFFSET = 20.0

plate = s3d.extrude("L bracket", s3d.poly([(-35, -46), (25, -46), (25, -34), (37, -34), (37, 46), (-35, 46)]), THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-22.5, 2.5), (33.5, 2.5), (-22.5, 6.5), (33.5, 6.5)])
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=-29, y=0, z=THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, PILOT_HOLE_DIA, depth=THICKNESS + BOSS_HEIGHT, on=(-29, 0))