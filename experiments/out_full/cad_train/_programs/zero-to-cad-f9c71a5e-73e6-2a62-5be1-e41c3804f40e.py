import sand3d as s3d

CAP_HEIGHT = 40
SHOULDER_HEIGHT = 8
BASE_RADIUS = 15
SHOULDER_RADIUS_OUTER = 12
WALL_THICKNESS = 2
SHOULDER_RADIUS_INNER = SHOULDER_RADIUS_OUTER - WALL_THICKNESS
SLOT_WIDTH = 2
SLOT_DEPTH = WALL_THICKNESS + 0.5
CHAMFER_SIZE = 0.5

cap = s3d.cylinder("Cap", BASE_RADIUS * 2, CAP_HEIGHT)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS_OUTER * 2, SHOULDER_HEIGHT), z=CAP_HEIGHT)
s3d.chamfer(shoulder, CHAMFER_SIZE, edges="top")
s3d.join(cap, shoulder)
slot = s3d.at(s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, CAP_HEIGHT + SLOT_WIDTH / 2), x=BASE_RADIUS - SLOT_DEPTH / 2)
cutters = s3d.at(slot, on=s3d.ring(3, 0))
s3d.cut(cap, cutters)