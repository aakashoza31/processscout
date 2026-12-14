import sand3d as s3d

INLET_RADIUS = 20.0
NOZZLE_RADIUS = 8.0
HEAD_HEIGHT = 60.0
SEGMENTS = 6
SEGMENT_HEIGHT = HEAD_HEIGHT / SEGMENTS
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0

body = s3d.cone("SprinklerHead", INLET_RADIUS * 2, HEAD_HEIGHT, d2=NOZZLE_RADIUS * 2)
cutter = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_HEIGHT, HEAD_HEIGHT)
cutter = s3d.at(cutter, x=NOZZLE_RADIUS + SLOT_WIDTH / 2)
s3d.cut(body, cutter)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")