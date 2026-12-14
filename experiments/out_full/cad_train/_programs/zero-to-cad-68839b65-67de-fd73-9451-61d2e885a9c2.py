import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 20.0
PLATE_THK = 5.0
BOSS_DIA = 40.0
BOSS_HGT = 10.0
BOSS_HOLE_DIA = 8.0
CHAMFER_DIST = 0.8
FILLET_RAD = 1.2

plate = s3d.extrude("plate", s3d.circle(OUTER_DIA), PLATE_THK)
s3d.hole(plate, INNER_DIA)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HGT), z=PLATE_THK)
s3d.join(plate, boss)
s3d.hole(plate, BOSS_HOLE_DIA)
s3d.chamfer(plate, CHAMFER_DIST, angle=10)
s3d.fillet(plate, FILLET_RAD)