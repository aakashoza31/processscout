import sand3d as s3d
import math

SHAFT_RADIUS = 4.7625
HEX_APOTHEM = 7.14
SHAFT_BOTTOM = -12.7
HEAD_BOTTOM = 25.4
HEAD_DEPTH = 5.95
CHAMFER_WIDTH = 0.508

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, HEAD_BOTTOM - SHAFT_BOTTOM)
s3d.chamfer(shaft, CHAMFER_WIDTH, edges="bottom")
head = s3d.extrude("hex_head", s3d.polygon(6, 2 * HEX_APOTHEM / math.cos(math.radians(30))), HEAD_DEPTH)
head = s3d.at(head, z=HEAD_BOTTOM - SHAFT_BOTTOM, rz=30)
s3d.chamfer(head, CHAMFER_WIDTH, edges="top")
s3d.join(shaft, head)