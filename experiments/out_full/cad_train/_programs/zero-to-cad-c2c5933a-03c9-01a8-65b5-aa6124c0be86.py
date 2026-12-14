import sand3d as s3d

OUTER_RADIUS = 25.0
SHOULDER_RADIUS = 18.0
BASE_BODY_HEIGHT = 15.0
SHOULDER_HEIGHT = 5.0
INSERT_RADIUS = 4.0
INSERT_DEPTH = 12.0
BASE_FILLET = 2.0
TOP_CHAMFER = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 3.0

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, BASE_BODY_HEIGHT)
shoulder = s3d.at(s3d.cylinder("Shoulder", 2 * SHOULDER_RADIUS, SHOULDER_HEIGHT), z=BASE_BODY_HEIGHT)
s3d.join(part, shoulder)
s3d.hole(part, 2 * INSERT_RADIUS, depth=INSERT_DEPTH, on=(0, 0))
slot = s3d.extrude("Underside slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH)
s3d.cut(part, slot)
s3d.chamfer(part, TOP_CHAMFER, edges="top")
s3d.fillet(part, BASE_FILLET, edges="bottom")