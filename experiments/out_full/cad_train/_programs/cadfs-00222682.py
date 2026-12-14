import sand3d as s3d
import math

CORNER = 45.25
TAB_EXTENT = 48.0
TAB_HALF_WIDTH = 25.0
THICKNESS = 2.0
HUB_RADIUS = 17.5
BORE_RADIUS = 7.5
WINDOW_OUTER_X = 32.43
WINDOW_OUTER_Y = 39.5
FILLET_RADIUS = 3.0

plate = s3d.extrude("Plate", s3d.poly([
    (-TAB_HALF_WIDTH, TAB_EXTENT), (TAB_HALF_WIDTH, TAB_EXTENT),
    (TAB_HALF_WIDTH, CORNER), (CORNER, CORNER),
    (CORNER, TAB_HALF_WIDTH), (TAB_EXTENT, TAB_HALF_WIDTH),
    (TAB_EXTENT, -TAB_HALF_WIDTH), (CORNER, -TAB_HALF_WIDTH),
    (CORNER, -CORNER), (TAB_HALF_WIDTH, -CORNER),
    (TAB_HALF_WIDTH, -TAB_EXTENT), (-TAB_HALF_WIDTH, -TAB_EXTENT),
    (-TAB_HALF_WIDTH, -CORNER), (-CORNER, -CORNER),
    (-CORNER, -TAB_HALF_WIDTH), (-TAB_EXTENT, -TAB_HALF_WIDTH),
    (-TAB_EXTENT, TAB_HALF_WIDTH), (-CORNER, TAB_HALF_WIDTH),
    (-CORNER, CORNER), (-TAB_HALF_WIDTH, CORNER),
]), THICKNESS)
window = s3d.poly([
    (8.32, 15.39),
    (WINDOW_OUTER_X, WINDOW_OUTER_Y),
    (-WINDOW_OUTER_X, WINDOW_OUTER_Y),
    (-8.32, 15.39),
    s3d.arc(center=(0, 0), r=HUB_RADIUS, start=61.6, end=118.4),
])
cutter = s3d.extrude("Window cutter", window, THICKNESS + 2)
s3d.cut(plate, s3d.at(cutter, on=s3d.ring(4, 0, angle=360)))
s3d.hole(plate, BORE_RADIUS * 2)
s3d.fillet(plate, min(FILLET_RADIUS, THICKNESS / 2), edges="all")