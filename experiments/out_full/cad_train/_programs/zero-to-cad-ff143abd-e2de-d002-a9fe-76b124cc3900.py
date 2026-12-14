import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
BASE_FILLET_VERT = 2.0
BASE_FILLET_BOTTOM = 1.0
HEX_FLAT_TO_FLAT = 50.0
HEX_HEIGHT = 12.0
HEX_WALL = 3.0
HOLE_DIA = 4.0
HOLE_RING_RADIUS = 18.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET_VERT), BASE_THICKNESS)
s3d.fillet(base, BASE_FILLET_BOTTOM, edges="bottom")
outer = s3d.extrude("hex rim", s3d.polygon(6, HEX_FLAT_TO_FLAT * 2 / math.sqrt(3)), HEX_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.fillet(outer, 1.0, edges="side")
s3d.join(base, outer)
inner = s3d.extrude("hex cavity", s3d.polygon(6, (HEX_FLAT_TO_FLAT - 2 * HEX_WALL) * 2 / math.sqrt(3)), HEX_HEIGHT + 1.0, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.fillet(inner, 1.0, edges="side")
s3d.cut(base, inner)
s3d.hole(base, HOLE_DIA, on=s3d.ring(6, HOLE_RING_RADIUS))