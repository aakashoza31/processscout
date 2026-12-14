import sand3d as s3d
import math

OUTER_RADIUS_BOTTOM = 40.0
OUTER_RADIUS_TOP = 35.0
FLANGE_HEIGHT = 10.0
CENTRAL_HOLE_DIA = 20.0
TAP_HOLE_DIA = 5.0
PATTERN_DIA = 15.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = FLANGE_HEIGHT * 0.6
RIB_LENGTH = OUTER_RADIUS_BOTTOM - CENTRAL_HOLE_DIA / 2.0

side_slope = (OUTER_RADIUS_BOTTOM - OUTER_RADIUS_TOP) / FLANGE_HEIGHT
side_offset = CHAMFER_DISTANCE / math.sqrt(1.0 + side_slope * side_slope)
side_z_offset = side_offset * side_slope
profile = [(0, 0), (OUTER_RADIUS_BOTTOM - CHAMFER_DISTANCE, 0), (OUTER_RADIUS_BOTTOM - side_offset, side_z_offset), (OUTER_RADIUS_TOP + side_offset, FLANGE_HEIGHT - side_z_offset), (OUTER_RADIUS_TOP - CHAMFER_DISTANCE, FLANGE_HEIGHT), (0, FLANGE_HEIGHT)]
flange = s3d.revolve("flange", profile)
rib = s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib_center = CENTRAL_HOLE_DIA / 2 + RIB_LENGTH / 2
rib = s3d.at(rib, x=rib_center, z=(FLANGE_HEIGHT - RIB_HEIGHT) / 2)
ribs = [rib]
for angle in (90, 180, 270):
    ribs.append(s3d.transform(s3d.copy(rib), rz=angle))
s3d.join(flange, ribs)
midplane = s3d.Frame((0, 0, FLANGE_HEIGHT / 2))
s3d.hole(flange, CENTRAL_HOLE_DIA, on=midplane, depth=FLANGE_HEIGHT + 2 * CHAMFER_DISTANCE)
