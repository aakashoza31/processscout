import sand3d as s3d

BASE_RADIUS = 20.0
BASE_HEIGHT = 8.0
LIP_HEIGHT = 2.0
FRAME_OUTER = 40.0
FRAME_INNER = 30.0
FRAME_HEIGHT = 10.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.0
HOLE_DEPTH = FRAME_HEIGHT + 2.0
HOLE_COUNT = 5
HOLE_SPACING = 8.0

lip = s3d.tube("Base lip", 2 * (BASE_RADIUS + LIP_HEIGHT), 2 * BASE_RADIUS, LIP_HEIGHT)
frame = s3d.extrude("Frame", s3d.rect(FRAME_OUTER, FRAME_OUTER), FRAME_HEIGHT)
frame = s3d.cut(frame, s3d.at(s3d.extrude("opening tool", s3d.rect(FRAME_INNER, FRAME_INNER), FRAME_HEIGHT + 2), z=-1))
s3d.chamfer(frame, CHAMFER_SIZE, edges="top")
frame = s3d.at(frame, z=LIP_HEIGHT)
s3d.at(lip, z=0)
s3d.hole(frame, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=LIP_HEIGHT + FRAME_HEIGHT))