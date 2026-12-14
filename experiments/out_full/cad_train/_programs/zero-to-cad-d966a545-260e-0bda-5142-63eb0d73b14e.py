import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 15.0
GROOVE_WIDTH = 4.0
GROOVE_RADIUS = INNER_RADIUS + GROOVE_WIDTH
BLOCK_HEIGHT = 30.0
GROOVE_START = BLOCK_HEIGHT * 0.4
GROOVE_DEPTH = 5.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = OUTER_RADIUS - 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = BLOCK_HEIGHT * 0.6
RIB_DEPTH = OUTER_RADIUS - INNER_RADIUS - 2.0
TOP_POCKET_WIDTH = OUTER_RADIUS * 0.8
TOP_POCKET_HEIGHT = OUTER_RADIUS * 0.2
TOP_POCKET_DEPTH = 6.0
CUTTER_EXTRA_DEPTH = OUTER_RADIUS

body = s3d.extrude("Base", s3d.circle(OUTER_RADIUS * 2), BLOCK_HEIGHT)
s3d.hole(body, INNER_RADIUS * 2)
groove_tool = s3d.tube("Groove cutter", GROOVE_RADIUS * 2, INNER_RADIUS * 2, GROOVE_DEPTH)
groove_tool = s3d.at(groove_tool, z=GROOVE_START)
s3d.cut(body, groove_tool)
s3d.soften(body, FILLET_RADIUS, angle=30)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(3, MOUNT_HOLE_RADIUS))
s3d.pocket(body, s3d.rect(TOP_POCKET_WIDTH, TOP_POCKET_HEIGHT), depth=TOP_POCKET_DEPTH)
rib_center = OUTER_RADIUS - RIB_DEPTH / 2
rib_tool = s3d.box("Side rib pocket", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH + CUTTER_EXTRA_DEPTH)
rib_tool = s3d.at(rib_tool, z=BLOCK_HEIGHT - RIB_DEPTH)
rib_tools = [s3d.at(s3d.copy(rib_tool), x=rib_center), s3d.at(s3d.copy(rib_tool), x=-rib_center)]
s3d.cut(body, rib_tools)
s3d.delete(rib_tool)