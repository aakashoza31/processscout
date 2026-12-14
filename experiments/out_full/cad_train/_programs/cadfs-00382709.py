import sand3d as s3d
import math

OUTER_RADIUS = 35.18
HOLE_RADIUS = 20.0
THICKNESS = 15.0
CHAMFER_WIDTH = 2.0
OUTER_SIDES = 8

blank = s3d.extrude("octagonal_blank", s3d.polygon(OUTER_SIDES, 2 * OUTER_RADIUS), THICKNESS)
s3d.hole(blank, 2 * HOLE_RADIUS)
s3d.chamfer(blank, CHAMFER_WIDTH, edges="top bottom", angle=30.0)
