import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
BOSS_DIAMETER = 22.0
BOSS_HEIGHT = 14.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 4.5
HOLE_SPACING = 30.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 20.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
ribs = s3d.extrude("ribs", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_OFFSET), RIB_HEIGHT)
rib_left = s3d.at(s3d.copy(ribs), x=-PLATE_LENGTH / 2 + RIB_OFFSET + RIB_WIDTH / 2, z=-RIB_HEIGHT)
rib_right = s3d.at(ribs, x=PLATE_LENGTH / 2 - RIB_OFFSET - RIB_WIDTH / 2, z=-RIB_HEIGHT)
s3d.join(plate, rib_left, rib_right)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(1, 0).move(z=PLATE_THICKNESS + BOSS_HEIGHT))