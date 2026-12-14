import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 8.0
WEB_WIDTH = 20.0
WEB_THICKNESS = 12.0
HOLE_DIA = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 12.0
FILLET_RADIUS = 2.0
RIB_LEN = 10.0
RIB_THICKNESS = 2.0

plate = s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
web = s3d.extrude("web", s3d.rect(WEB_WIDTH, LEAF_WIDTH), WEB_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.fillet(web, FILLET_RADIUS, edges="side")
s3d.join(plate, web)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, HOLE_SPACING, WEB_WIDTH + 2 * HOLE_OFFSET))
rib_tool = s3d.extrude("rib pocket cutter", s3d.rect(RIB_LEN, LEAF_WIDTH - 10), RIB_THICKNESS)
s3d.cut(plate, s3d.at(rib_tool, x=-LEAF_LENGTH / 2 + RIB_LEN / 2), s3d.at(s3d.copy(rib_tool), x=LEAF_LENGTH / 2 - RIB_LEN / 2))