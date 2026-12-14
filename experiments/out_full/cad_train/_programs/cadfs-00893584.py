import sand3d as s3d
import math

HEX_RADIUS = 6 * 2 / math.sqrt(3)
HEX_HALF_WIDTH = 6
HEX_HALF_HEIGHT = 3.46
DEPTH = 7
OFFSET = 25
HOLE_DIAMETER = 8.5
HOLE_RADIUS = HOLE_DIAMETER / 2
CHAMFER_WIDTH = 1

body = s3d.extrude("Hex prism", s3d.polygon(6, 2 * HEX_RADIUS), DEPTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top bottom")
s3d.hole(body, HOLE_DIAMETER)