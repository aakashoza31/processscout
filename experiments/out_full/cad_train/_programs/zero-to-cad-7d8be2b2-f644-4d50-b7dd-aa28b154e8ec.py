import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
OUTER_CHAMFER = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_FROM_EDGE = 8.0
RIB_WIDTH = 6.0
RIB_LENGTH = 25.0
RIB_HEIGHT = 10.0
BOSS_FILLET = 0.5

plate = s3d.cylinder("Plate", PLATE_DIAMETER, PLATE_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.fillet(boss, BOSS_FILLET, edges="top")
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
rib_profile = s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=OUTER_CHAMFER)
ribs = s3d.extrude("Ribs", rib_profile, RIB_HEIGHT)
ribs = s3d.at(ribs, z=PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(4, BOSS_DIAMETER / 2 + RIB_LENGTH / 2))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(8, PLATE_DIAMETER / 2 - HOLE_OFFSET_FROM_EDGE))