import sand3d as s3d

PLATE_RADIUS = 45.0
PLATE_THICKNESS = 5.0
RIB_COUNT = 6
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
HOLE_DIA = 6.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 2.5
ARRAY_COUNT = 12
ARRAY_RADIUS = 30.0
CHAMFER_DIST = 1.0

plate = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), PLATE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_LENGTH / 2 - RIB_WIDTH / 2))
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIA, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=s3d.ring(ARRAY_COUNT, ARRAY_RADIUS))
s3d.chamfer(plate, CHAMFER_DIST)