import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 10.0
FIN_HEIGHT = 40.0
FIN_THICKNESS = 5.0
FIN_WIDTH = 8.0
FIN_COUNT = 12
CENTRAL_HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 20.0
REAR_BOSS_RADIUS = 8.0
REAR_BOSS_OFFSET = 5.0
REAR_BOSS_HEIGHT = 5.0

TOTAL_HEIGHT = BASE_HEIGHT + FIN_HEIGHT
FIN_RADIUS = BASE_RADIUS + FIN_THICKNESS / 2 - 0.5
REAR_BOSS_CENTER_X = -BASE_RADIUS - REAR_BOSS_OFFSET
REAR_BOSS_CENTER_Z = BASE_HEIGHT / 2

result = s3d.cylinder("central cylinder", BASE_RADIUS * 2, TOTAL_HEIGHT)
result = s3d.at(result, z=0)
# Cylinder maker starts at zero; the fins are a repeated radial set spanning z=10..50.
fins = s3d.at(s3d.box("fin", FIN_THICKNESS, FIN_WIDTH, FIN_HEIGHT), on=s3d.ring(FIN_COUNT, FIN_RADIUS), z=BASE_HEIGHT)
result = s3d.join(result, fins)
boss = s3d.at(s3d.cylinder("rear boss", REAR_BOSS_RADIUS * 2, REAR_BOSS_HEIGHT), x=REAR_BOSS_CENTER_X, z=REAR_BOSS_CENTER_Z)
result = s3d.join(result, boss)
s3d.hole(result, CENTRAL_HOLE_DIAMETER, on=(0, 0))
s3d.hole(result, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS, start=0, angle=360))