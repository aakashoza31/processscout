import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 6.0
OUTER_CHAMFER = 1.5
FRAME_MARGIN = 8.0
FRAME_HEIGHT = 12.0
HOLE_DIAMETER = 10.0
CENTRAL_POCKET_WIDTH = 30.0
CENTRAL_POCKET_DEPTH = 5.0
RIB_THICKNESS = 2.0

FRAME_SIDE = BASE_WIDTH - 2 * FRAME_MARGIN
TRIANGLE_RADIUS = FRAME_SIDE / 2

body = s3d.extrude("Part", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=OUTER_CHAMFER), BASE_THICKNESS)
body = s3d.at(body, z=RIB_THICKNESS)
rib = s3d.extrude("BottomRib", s3d.rect(BASE_WIDTH - 10, BASE_LENGTH - 10), RIB_THICKNESS)
s3d.join(body, rib)
frame = s3d.extrude("Frame", s3d.polygon(3, 2 * TRIANGLE_RADIUS), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS + RIB_THICKNESS, rz=90)
s3d.join(body, frame)
pocket = s3d.extrude("Pocket", s3d.rect(CENTRAL_POCKET_WIDTH, CENTRAL_POCKET_WIDTH), CENTRAL_POCKET_DEPTH)
pocket = s3d.at(pocket, z=BASE_THICKNESS + FRAME_HEIGHT + RIB_THICKNESS - CENTRAL_POCKET_DEPTH)
s3d.cut(body, pocket)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(3, TRIANGLE_RADIUS, start=90).move(z=RIB_THICKNESS))