import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = BASE_HEIGHT * 0.8
SLOT_DEPTH = BASE_THICKNESS - 2.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
THREAD_BOSS_DIAMETER = 12.0
THREAD_BOSS_HEIGHT = 6.0
HEX_FLAT_DISTANCE = 10.0
HEX_DEPTH = 3.0
CENTRAL_HOLE_DIAMETER = 4.5
CUTTER_EXTRA = 1.0

plate = s3d.extrude("plate", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
boss = s3d.at(s3d.cylinder("boss", THREAD_BOSS_DIAMETER, THREAD_BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, boss)
boss_top = s3d.Frame((0, 0, BASE_THICKNESS + THREAD_BOSS_HEIGHT))
s3d.pocket(plate, s3d.polygon(6, HEX_FLAT_DISTANCE * 2 / 3 ** 0.5), depth=HEX_DEPTH, on=boss_top.turn(rz=30))
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, depth=THREAD_BOSS_HEIGHT + CUTTER_EXTRA, on=boss_top)