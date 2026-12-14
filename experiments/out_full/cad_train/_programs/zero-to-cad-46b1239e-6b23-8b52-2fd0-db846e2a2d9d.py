import sand3d as s3d
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 20.0
FIN_THICKNESS = 3.0
FIN_LENGTH = 25.0
FIN_HEIGHT = 30.0
FIN_COUNT = 8
CENTRAL_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 45.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.8
OVERLAP = 0.4
fin_center_x = BOSS_RADIUS + FIN_LENGTH / 2 - OVERLAP
inner_x = fin_center_x - FIN_LENGTH / 2
outer_x = fin_center_x + FIN_LENGTH / 2
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
fin_profile = s3d.poly([(inner_x, -FIN_THICKNESS / 2), (outer_x - CHAMFER_DIST, -FIN_THICKNESS / 2), (outer_x, -FIN_THICKNESS / 2 + CHAMFER_DIST), (outer_x, FIN_THICKNESS / 2 - CHAMFER_DIST), (outer_x - CHAMFER_DIST, FIN_THICKNESS / 2), (inner_x, FIN_THICKNESS / 2)])
fin = s3d.extrude("Fin", fin_profile, FIN_HEIGHT)
fins = s3d.at(fin, z=BOSS_HEIGHT, on=s3d.ring(FIN_COUNT, 0))
s3d.join(boss, fins)
s3d.hole(boss, CENTRAL_HOLE_DIA, depth=BOSS_HEIGHT + FIN_HEIGHT, on=(0, 0))
s3d.fillet(boss, FILLET_RADIUS, edges="top")
