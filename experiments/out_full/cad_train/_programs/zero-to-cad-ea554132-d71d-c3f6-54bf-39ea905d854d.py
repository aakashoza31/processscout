import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_HEIGHT = 6.0
BASE_FILLET = 2.0
BOTTOM_FILLET = 1.0
HEX_OUTER_RADIUS = 30.0
HEX_INNER_RADIUS = 24.0
FRAME_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_DEPTH = 4.0
RIB_HEIGHT = BASE_HEIGHT
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 4.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_HEIGHT)
s3d.fillet(base, BASE_FILLET, edges="side")
s3d.fillet(base, BOTTOM_FILLET, edges="bottom")
outer = s3d.extrude("frame", s3d.polygon(6, HEX_OUTER_RADIUS * 2), FRAME_HEIGHT, on=base.face("top"))
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")
s3d.join(base, outer)
inner = s3d.extrude("opening", s3d.polygon(6, HEX_INNER_RADIUS * 2), FRAME_HEIGHT + 0.1, on=base.face("top"))
s3d.cut(base, inner)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.ring(6, HEX_OUTER_RADIUS - RIB_DEPTH / 2).move(z=-RIB_HEIGHT))
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(6, (HEX_OUTER_RADIUS + HEX_INNER_RADIUS) / 2).move(z=BASE_HEIGHT + FRAME_HEIGHT))