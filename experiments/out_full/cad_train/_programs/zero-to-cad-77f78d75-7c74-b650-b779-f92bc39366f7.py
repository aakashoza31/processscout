import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
CORNER_FILLET = 3.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 22.0
FRAME_HEIGHT = 12.0
SCREW_HOLE_DIAMETER = 4.0
HOLE_OFFSET_RADIUS = 30.0
CENTRAL_BOSS_RADIUS = 8.0
CENTRAL_BOSS_HEIGHT = 8.0
EDGE_CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_FILLET), BASE_THICKNESS)
frame = s3d.at(s3d.cylinder("outer_frame", 2 * FRAME_OUTER_RADIUS, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(frame, EDGE_CHAMFER, edges="top")
s3d.join(base, frame)
s3d.hole(base, 2 * FRAME_INNER_RADIUS, depth=FRAME_HEIGHT, on=base.face("top").offset(FRAME_HEIGHT))
boss = s3d.at(s3d.cylinder("central_boss", 2 * CENTRAL_BOSS_RADIUS, CENTRAL_BOSS_HEIGHT), z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET_RADIUS))