import sand3d as s3d
import math

WIDTH = 50.0
DEPTH = 30.0
HEIGHT = 40.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 4.0
HEX_FLAT_TO_FLAT = 8.0
HEX_DEPTH = 12.0
CORNER_FILLET = 3.0
EDGE_CHAMFER = 1.0

part = s3d.extrude("Part", s3d.rect(WIDTH, DEPTH, r=CORNER_FILLET), HEIGHT)
s3d.pocket(part, s3d.polygon(6, HEX_FLAT_TO_FLAT / math.cos(math.pi / 6)), depth=HEX_DEPTH, on=part.face("top"))
s3d.chamfer(part, EDGE_CHAMFER, edges="bottom")