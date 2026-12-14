import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 8.0
FRAME_BASE = 55.0
FRAME_HEIGHT_SKETCH = 45.0
FRAME_FILLET = 1.5
BASE_EDGE_FILLET = 2.0
BASE_BOTTOM_FILLET = 1.0
CORNER_HOLE_DIA = 6.0
CORNER_HOLE_OFFSET = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = FRAME_HEIGHT + 0.5
CHAMFER_DISTANCE = 0.5

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, BASE_EDGE_FILLET, edges="side")
s3d.fillet(base, BASE_BOTTOM_FILLET, edges="bottom")
frame = s3d.extrude("Frame", s3d.poly([(-FRAME_BASE / 2, -FRAME_HEIGHT_SKETCH / 2), (FRAME_BASE / 2, -FRAME_HEIGHT_SKETCH / 2), (0, FRAME_HEIGHT_SKETCH / 2)]), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.fillet(frame, FRAME_FILLET, edges="side")
s3d.join(base, frame)
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.hole(base, CORNER_HOLE_DIA, on=s3d.grid(2, 2, 2 * CORNER_HOLE_OFFSET, 2 * CORNER_HOLE_OFFSET))