import sand3d as s3d
import math

WIDTH = 70.0
DEPTH = 30.0
THICKNESS = 6.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
CHAMFER_ANGLE = 30.0
HOLE1_POSITION = 20.0
HOLE_DIAMETER = 5.0
HOLE_CBORE_DIAMETER = 9.0
HOLE_CBORE_DEPTH = 3.0
HOLE2_POSITION = 50.0

chamfer_dist = min(1.0, THICKNESS * math.tan(math.radians(CHAMFER_ANGLE)))
rib_length = math.hypot(WIDTH, DEPTH)
rib_angle = math.degrees(math.atan2(DEPTH, WIDTH))
base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=chamfer_dist), THICKNESS)
rib = s3d.at(s3d.extrude("DiagonalRib", s3d.rect(rib_length, RIB_THICKNESS, chamfer=chamfer_dist), RIB_HEIGHT), z=THICKNESS, rz=rib_angle)
base = s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=THICKNESS, on=[(-WIDTH / 2 + HOLE1_POSITION, 0), (-WIDTH / 2 + HOLE2_POSITION, 0)])
for position in (HOLE1_POSITION, HOLE2_POSITION):
    s3d.pocket(base, s3d.circle(HOLE_CBORE_DIAMETER), depth=HOLE_CBORE_DEPTH, on=s3d.Frame((-WIDTH / 2 + position, 0, 0), normal=(0, 0, -1)))