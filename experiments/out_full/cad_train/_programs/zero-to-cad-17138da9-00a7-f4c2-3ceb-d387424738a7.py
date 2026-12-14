import sand3d as s3d
import math

HEX_RADIUS = 30
HEIGHT = 20
WALL_THICKNESS = 4
BOLT_DIAMETER = 10
CHAMFER = 1
TAB_WIDTH = 8
TAB_DEPTH = 4
TAB_HEIGHT = 5

INNER_RADIUS = HEX_RADIUS - WALL_THICKNESS
CHAMFER_RADIAL_OFFSET = CHAMFER / math.cos(math.radians(30))
UPPER_OUTER_RADIUS = HEX_RADIUS - CHAMFER_RADIAL_OFFSET
UPPER_INNER_RADIUS = INNER_RADIUS + CHAMFER_RADIAL_OFFSET
UPPER_Z = HEIGHT - CHAMFER
TAB_OFFSET = HEX_RADIUS - WALL_THICKNESS / 2 + TAB_DEPTH / 2

socket = s3d.extrude("XMountSocket", s3d.polygon(6, HEX_RADIUS * 2), HEIGHT)
inner = s3d.extrude("inner", s3d.polygon(6, INNER_RADIUS * 2), HEIGHT)
s3d.cut(socket, inner)
s3d.chamfer(socket, CHAMFER, edges="top")
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), on=s3d.ring(3, TAB_OFFSET), z=HEIGHT / 2)
s3d.join(socket, tabs)