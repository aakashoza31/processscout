import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
HEX_HEIGHT = 30.0
THREAD_DIAMETER = 30.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_SPACING = 40.0
CHAMFER_DISTANCE = 1.0

body = s3d.extrude("Hexagonal body", s3d.polygon(6, HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))), HEX_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")
s3d.hole(body, THREAD_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_SPACING / 2))