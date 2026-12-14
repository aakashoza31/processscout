import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 12.0
FRAME_THICKNESS = 4.0
BASE_CHAMFER = 1.0
FRAME_CHAMFER = 0.8
HOLE_DIAMETER = 5.0
HOLE_CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
s3d.chamfer(base, BASE_CHAMFER, edges="side")
frame = s3d.extrude("frame", s3d.rect(BASE_WIDTH, BASE_LENGTH), FRAME_HEIGHT)
opening = s3d.extrude("opening", s3d.rect(BASE_WIDTH - 2 * FRAME_THICKNESS, BASE_LENGTH - 2 * FRAME_THICKNESS), FRAME_HEIGHT + 0.2)
s3d.at(opening, z=-0.1)
s3d.cut(frame, opening)
s3d.chamfer(frame, FRAME_CHAMFER, edges="side")
s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
holes = s3d.grid(2, 2, BASE_WIDTH - FRAME_THICKNESS, BASE_LENGTH - FRAME_THICKNESS).move(z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + FRAME_HEIGHT, on=holes)
s3d.chamfer(base, HOLE_CHAMFER, edges="top")