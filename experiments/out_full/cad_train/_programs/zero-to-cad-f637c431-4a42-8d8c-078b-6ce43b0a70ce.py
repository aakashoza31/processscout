import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 8.0
FRAME_OUTER_DIAMETER = 90.0
FRAME_INNER_DIAMETER = 78.0
SLOT_CENTER_RADIUS = 30.0
SLOT_DIAMETER = 12.0
SCREW_HOLE_DIAMETER = 3.0
CORNER_OFFSET = 20.0
CHAMFER_DISTANCE = 0.5

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame_outer = s3d.extrude("Raised hexagonal frame", s3d.polygon(6, FRAME_OUTER_DIAMETER), FRAME_HEIGHT)
frame_inner = s3d.extrude("Frame opening", s3d.polygon(6, FRAME_INNER_DIAMETER), FRAME_HEIGHT)
s3d.at(frame_outer, z=BASE_THICKNESS)
s3d.at(frame_inner, z=BASE_THICKNESS)
s3d.cut(frame_outer, frame_inner)
s3d.join(base, frame_outer)
s3d.hole(base, SLOT_DIAMETER, on=s3d.ring(12, SLOT_CENTER_RADIUS), depth=BASE_THICKNESS + FRAME_HEIGHT)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * CORNER_OFFSET, 2 * CORNER_OFFSET))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=1.0)