import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 30.0
OUTER_DEPTH = 15.0
CORNER_RADIUS = 5.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 8.0
BOLT_HOLE_DIA = 6.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 4.0
RIB_HEIGHT = OUTER_HEIGHT - 2 * CORNER_RADIUS
RIB_DEPTH = 3.0

base = s3d.extrude("base", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), OUTER_DEPTH)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH + RIB_DEPTH / 3, on=base.face("top"))
s3d.hole(base, BOLT_HOLE_DIA)
rib_offset = OUTER_WIDTH / 2 - CORNER_RADIUS - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("guide ribs", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), x=rib_offset, z=OUTER_DEPTH)
rib_mirror = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(base, ribs, rib_mirror)