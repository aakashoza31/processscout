import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_HEIGHT = 10.0
RING_WIDTH = 10.0
RING_HEIGHT = 5.0
THROUGH_HOLE_DIAMETER = 20.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = BASE_DIAMETER / 2 - 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 2.5

base = s3d.extrude("base", s3d.circle(BASE_DIAMETER), BASE_HEIGHT)
disk = s3d.at(s3d.extrude("raised disk", s3d.circle(BASE_DIAMETER + 2 * RING_WIDTH), RING_HEIGHT), z=BASE_HEIGHT)
boss = s3d.at(s3d.extrude("boss", s3d.circle(BOSS_DIAMETER), BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(base, disk, boss)
s3d.hole(base, THROUGH_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0, angle=360))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")