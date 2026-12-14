import sand3d as s3d

LEAF_LENGTH = 70.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 4.0
OVAL_WIDTH = 30.0
OVAL_HEIGHT = 15.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_SPACING = (LEAF_LENGTH * 0.6) / (HOLE_COUNT - 1)
EDGE_CHAMFER = 0.8
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_OFFSET = 5.0
RIB_SPACING = 8.0

leaf = s3d.at(s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS), y=3, z=5)
ellipse_tool = s3d.at(s3d.extrude("ellipse_tool", s3d.ellipse(OVAL_WIDTH * 2, OVAL_HEIGHT * 2), LEAF_THICKNESS + 2), y=3, z=4)
s3d.cut(leaf, ellipse_tool)
s3d.chamfer(leaf, EDGE_CHAMFER)
rib_y_length = LEAF_WIDTH - 2 * RIB_OFFSET + 3 * RIB_SPACING
ribs = s3d.at(s3d.box("ribs", RIB_WIDTH, rib_y_length, RIB_HEIGHT), z=0)
