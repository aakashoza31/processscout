import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_FILLET = 1.5
VERTICAL_FILLET = 2.0
RIB_LENGTH = 30.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 10.0
BOSS_OUTER_RADIUS = 20.0
BOSS_INNER_RADIUS = 12.0
BOSS_HEIGHT = 8.0
BOSS_FILLET = 1.0
TOP_CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_RADIUS_CENTER = 15.0

plate = s3d.extrude("plate", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.fillet(plate, VERTICAL_FILLET, edges="all")
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, 2 * RIB_OFFSET, 2 * RIB_OFFSET), z=-RIB_HEIGHT + BASE_THICKNESS / 100)
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_OUTER_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.fillet(boss, BOSS_FILLET, edges="all")
s3d.join(plate, boss)
s3d.hole(plate, 2 * BOSS_INNER_RADIUS, on=(0, 0), depth=BOSS_HEIGHT + BASE_THICKNESS / 100)
s3d.chamfer(plate, TOP_CHAMFER, edges="top")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS_CENTER), depth=BASE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT)
s3d.at(plate, z=RIB_HEIGHT - BASE_THICKNESS / 100)