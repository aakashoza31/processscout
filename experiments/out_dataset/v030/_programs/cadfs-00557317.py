import sand3d as s3d
import math

TUBE_OUTER_RADIUS = 28.5
TUBE_INNER_RADIUS = 24.5
FLANGE_OUTER_RADIUS = 31
FLANGE_HEIGHT = 10
TUBE_LENGTH = 150
BASE_OFFSET = 25
HOLE_DIAMETER = 8.5
HOLE_HEIGHT = 37.0
RIB_START = (9.87, 29.39)
RIB_END = (9.07, 27.02)
RIB_HEIGHT = 20

tube = s3d.tube("tube", 2 * TUBE_OUTER_RADIUS, 2 * TUBE_INNER_RADIUS, TUBE_LENGTH)
flange = s3d.tube("flange", 2 * FLANGE_OUTER_RADIUS, 2 * TUBE_INNER_RADIUS, FLANGE_HEIGHT)
tube = s3d.join(tube, flange)
s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, 0, HOLE_HEIGHT - BASE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)), depth=2 * (FLANGE_OUTER_RADIUS + 2))
dx = RIB_END[0] - RIB_START[0]
dy = RIB_END[1] - RIB_START[1]
rib = s3d.box("rib", math.hypot(dx, dy), 0.5, RIB_HEIGHT)
rib = s3d.at(rib, x=(RIB_START[0] + RIB_END[0]) / 2, y=(RIB_START[1] + RIB_END[1]) / 2, rz=math.degrees(math.atan2(dy, dx)))
rib2 = s3d.transform(s3d.copy(rib), rz=180)
s3d.join(tube, rib, rib2)