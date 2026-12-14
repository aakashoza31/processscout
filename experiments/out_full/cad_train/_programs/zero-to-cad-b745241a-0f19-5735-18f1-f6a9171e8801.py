import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 2.0
RIM_WIDTH = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
HEX_SIDE = 3.0
HEX_COUNT = 6
CHAMFER = 0.5
CLEARANCE = 2.0

INNER_WIDTH = PLATE_WIDTH - 2 * RIM_WIDTH
INNER_DEPTH = PLATE_DEPTH - 2 * RIM_WIDTH
TOTAL_HEIGHT = BASE_THICKNESS + RIM_HEIGHT + BOSS_HEIGHT
ARRAY_RADIUS = BOSS_DIAMETER / 2 + CLEARANCE

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER), BASE_THICKNESS + RIM_HEIGHT)
s3d.pocket(plate, s3d.rect(INNER_WIDTH, INNER_DEPTH, chamfer=CHAMFER), depth=RIM_HEIGHT, on=plate.face("top"))
# restore the central bridge and add the raised boss
bridge = s3d.at(s3d.cylinder("bridge", RIM_WIDTH, RIM_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, bridge)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS + RIM_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HEX_SIDE, depth=TOTAL_HEIGHT, on=s3d.ring(HEX_COUNT, ARRAY_RADIUS).move(z=TOTAL_HEIGHT))