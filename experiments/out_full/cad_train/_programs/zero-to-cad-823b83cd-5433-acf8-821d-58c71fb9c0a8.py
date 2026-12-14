import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_FILLET_RADIUS = 2.0
FRAME_HEIGHT = 8.0
FRAME_OUTER_RADIUS = 12.5
FRAME_THICKNESS = 4.0
FRAME_INNER_RADIUS = 10.5
CLEARANCE_HOLE_DIAMETER = 5.0
HOLE_RING_RADIUS = 16.5
FRAME_CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET_RADIUS), BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.polygon(6, FRAME_OUTER_RADIUS), FRAME_HEIGHT)
frame = s3d.chamfer(frame, FRAME_CHAMFER, edges="side")
opening = s3d.extrude("opening", s3d.polygon(6, FRAME_INNER_RADIUS), FRAME_HEIGHT + BASE_THICKNESS)
frame = s3d.cut(frame, s3d.at(opening, z=-1))
frame = s3d.at(frame, z=BASE_THICKNESS - BASE_THICKNESS / 1000.0)
s3d.join(base, frame)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(6, HOLE_RING_RADIUS, start=0, angle=60))