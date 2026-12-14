import sand3d as s3d
import math

OUTER_RADIUS = 45
INNER_RADIUS = 30
TAB_WIDTH = 12
TAB_HEIGHT = 6
THICKNESS = 10
HEX_FLAT_TO_FLAT = 8
HEX_DEPTH = THICKNESS + 2
HEX_COUNT = 8
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 25
CHAMFER_DIST = 1
MID_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2
HEX_CIRCUMRADIUS = HEX_FLAT_TO_FLAT / math.sqrt(3)

ring = s3d.extrude("ring", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
hex_tool = s3d.extrude("hex_slot", s3d.polygon(6, 2 * HEX_CIRCUMRADIUS), HEX_DEPTH)
hex_tools = s3d.at(hex_tool, on=s3d.ring(HEX_COUNT, MID_RADIUS), z=-1)
s3d.cut(ring, hex_tools)
s3d.chamfer(ring, CHAMFER_DIST, edges="hex_slot.side")