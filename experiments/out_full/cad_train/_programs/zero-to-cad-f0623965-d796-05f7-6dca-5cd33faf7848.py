import sand3d as s3d
BASE_DIAMETER = 80.0
BASE_THICKNESS = 15.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 20.0
SEAT_DIAMETER = 25.0
SEAT_DEPTH = 10.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 10.0
SLOT_COUNT = 6
SLOT_RADIUS = 35.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 30.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_SPACING = 10.0
CUTTER_EXTRA = 1.0
base = s3d.cylinder('Base', BASE_DIAMETER, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder('Boss', BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, SEAT_DIAMETER, depth=SEAT_DEPTH, on=(0, 0, BASE_THICKNESS + BOSS_HEIGHT))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
rib_length = BASE_DIAMETER - 2 * RIB_SPACING
rib1 = s3d.at(s3d.box('Horizontal rib', rib_length, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
rib2 = s3d.at(s3d.box('Vertical rib', RIB_WIDTH, rib_length, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib1, rib2)