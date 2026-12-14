import sand3d as s3d

OUTER_DIAMETER = 100.0
PLATE_THICKNESS = 8.0
BEARING_OUTER_DIA = 50.0
BEARING_INNER_DIA = 30.0
SEAT_DEPTH = 4.0
RIM_WIDTH = 12.0
RIM_HEIGHT = 6.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = 35.0
BOSS_DIA = 6.0
BOSS_HEIGHT = 2.0
BOSS_RADIUS = (BEARING_OUTER_DIA / 2 + OUTER_DIAMETER / 2) / 2

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, BEARING_INNER_DIA, depth=PLATE_THICKNESS + SEAT_DEPTH + RIM_HEIGHT)
s3d.pocket(plate, s3d.circle(BEARING_OUTER_DIA), depth=SEAT_DEPTH, on=plate.face("top"))
rim = s3d.tube("rim", OUTER_DIAMETER + 2 * RIM_WIDTH, OUTER_DIAMETER, RIM_HEIGHT)
s3d.join(plate, s3d.at(rim, z=0))
s3d.hole(plate, MOUNT_HOLE_DIA, depth=PLATE_THICKNESS + SEAT_DEPTH + RIM_HEIGHT, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=0)
s3d.join(plate, s3d.at(boss, on=s3d.ring(4, BOSS_RADIUS)))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")