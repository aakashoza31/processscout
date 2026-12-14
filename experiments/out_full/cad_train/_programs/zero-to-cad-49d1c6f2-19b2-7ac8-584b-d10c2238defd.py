import sand3d as s3d

HEATSINK_TOTAL_HEIGHT = 70.0
BOSS_HEIGHT = 30.0
BOSS_RADIUS = 10.0
FIN_HEIGHT = 30.0
FIN_OUTER_RADIUS = 40.0
BASE_THICKNESS = 5.0
PROBE_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_RADIUS = 12.0
FILLET_RADIUS = 0.5

heatsink = s3d.extrude("Heatsink", s3d.circle(FIN_OUTER_RADIUS * 2), BASE_THICKNESS)
lower_boss = s3d.at(s3d.cylinder("LowerBoss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
fin = s3d.at(s3d.cylinder("Fin", FIN_OUTER_RADIUS * 2, FIN_HEIGHT), z=BASE_THICKNESS + BOSS_HEIGHT)
upper_boss_height = HEATSINK_TOTAL_HEIGHT - (BOSS_HEIGHT + FIN_HEIGHT)
upper_boss = s3d.at(s3d.cylinder("UpperBoss", BOSS_RADIUS * 2, upper_boss_height), z=BASE_THICKNESS + BOSS_HEIGHT + FIN_HEIGHT)
s3d.join(heatsink, lower_boss, fin, upper_boss)
s3d.fillet(heatsink, FILLET_RADIUS)
s3d.hole(heatsink, PROBE_HOLE_DIAMETER)
s3d.hole(heatsink, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))