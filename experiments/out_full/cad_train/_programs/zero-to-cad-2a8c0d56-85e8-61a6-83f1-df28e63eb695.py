import sand3d as s3d
import math

OUTER_DIA = 80.0
INNER_DIA = 30.0
PLATE_THK = 5.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 8.0
CHAMFER_DIST = 0.4
BLIND_HOLE_DIA = 8.0
BLIND_HOLE_DEPTH = 4.0
BLIND_HOLE_RADIUS = (OUTER_DIA / 2) - 12.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
RIB_COUNT = 4
POCKET_DIA = 12.0
POCKET_DEPTH = 2.0

plate = s3d.extrude("washer", s3d.circle(OUTER_DIA), PLATE_THK)
s3d.hole(plate, INNER_DIA)
rib_length = OUTER_DIA / 2 - INNER_DIA / 2
rib_center_radius = (OUTER_DIA / 2 + INNER_DIA / 2) / 2
rib_bottom = PLATE_THK - 0.01
rib_actual_height = RIB_HEIGHT + 0.01
rib = s3d.extrude("rib", s3d.rect(rib_length, RIB_WIDTH), rib_actual_height)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius), z=rib_bottom)
s3d.join(plate, ribs)
holes = s3d.ring(4, BLIND_HOLE_RADIUS)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=holes)
s3d.chamfer(plate, CHAMFER_DIST, angle=1)
