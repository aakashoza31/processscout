import sand3d as s3d

BASE_WIDTH = 45.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 27.5
BOSS_RADIUS = 20.0
BOSS_HEIGHT = 9.0
BORE_RADIUS = 15.35
MOUNT_HOLE_OFFSET = 15.5
MOUNT_HOLE_RADIUS = 2.0
SCALLOP_RADIUS = 4.0
SCALLOP_CUT_DEPTH = 25.0

base = s3d.extrude("Flange", s3d.rect(BASE_WIDTH, BASE_WIDTH), BASE_THICKNESS)
clipper = s3d.at(s3d.cylinder("clipper", 2 * BASE_CORNER_RADIUS, BASE_THICKNESS + 2), z=-1)
base = s3d.intersect(base, clipper)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, 2 * BORE_RADIUS)
s3d.hole(base, 2 * SCALLOP_RADIUS, depth=SCALLOP_CUT_DEPTH, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))