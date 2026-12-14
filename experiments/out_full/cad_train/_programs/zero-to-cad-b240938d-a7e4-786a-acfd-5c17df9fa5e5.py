import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 30.0
HEX_THICKNESS = 12.0
THREAD_DIAMETER = 10.0
CHAMFER_SIZE = 1.0

nut = s3d.extrude("Nut", s3d.polygon(6, HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))), HEX_THICKNESS)
s3d.chamfer(nut, CHAMFER_SIZE, edges="top")
s3d.hole(nut, THREAD_DIAMETER)
