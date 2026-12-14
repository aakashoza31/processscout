import sand3d as s3d

PLATE_WIDTH = 72.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 3.0
TAB_DEPTH = 3.0
SIDE_TAB_WIDTH = 3.0
BOTTOM_TOP_TAB_WIDTH = 20.0
UPPER_EXTENSION_HEIGHT = 3.0
SLOT_WIDTH = 57.0
SLOT_HEIGHT = 3.0
SLOT_CENTER_Y = 15.0

part = s3d.box("Mesh", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Four broad tabs extending the top and bottom edges.
tabs = s3d.at(s3d.box("edge tabs", BOTTOM_TOP_TAB_WIDTH, TAB_DEPTH, PLATE_THICKNESS), x=-26, y=41.5)
tabs = s3d.join(tabs, s3d.at(s3d.box("edge tab", BOTTOM_TOP_TAB_WIDTH, TAB_DEPTH, PLATE_THICKNESS), x=26, y=41.5))
tabs = s3d.join(tabs, s3d.at(s3d.box("edge tab", BOTTOM_TOP_TAB_WIDTH, TAB_DEPTH, PLATE_THICKNESS), x=-26, y=-41.5))
tabs = s3d.join(tabs, s3d.at(s3d.box("edge tab", BOTTOM_TOP_TAB_WIDTH, TAB_DEPTH, PLATE_THICKNESS), x=26, y=-41.5))
# Four side tabs.
tabs = s3d.join(tabs, s3d.at(s3d.box("side tab", SIDE_TAB_WIDTH, 20.0, PLATE_THICKNESS), x=-37.5, y=30))
tabs = s3d.join(tabs, s3d.at(s3d.box("side tab", SIDE_TAB_WIDTH, 20.0, PLATE_THICKNESS), x=-37.5, y=-30))
tabs = s3d.join(tabs, s3d.at(s3d.box("side tab", SIDE_TAB_WIDTH, 20.0, PLATE_THICKNESS), x=37.5, y=30))
tabs = s3d.join(tabs, s3d.at(s3d.box("side tab", SIDE_TAB_WIDTH, 20.0, PLATE_THICKNESS), x=37.5, y=-30))
# Upper and lower raised extensions.
for_dummy = 0
ext = s3d.at(s3d.box("extension", SIDE_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=-37.5, y=44.5)
ext = s3d.join(ext, s3d.at(s3d.box("extension", SIDE_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=37.5, y=44.5))
ext = s3d.join(ext, s3d.at(s3d.box("extension", SIDE_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=-37.5, y=-44.5))
ext = s3d.join(ext, s3d.at(s3d.box("extension", SIDE_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=37.5, y=-44.5))
ext = s3d.join(ext, s3d.at(s3d.box("extension", BOTTOM_TOP_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=-26, y=44.5))
ext = s3d.join(ext, s3d.at(s3d.box("extension", BOTTOM_TOP_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=26, y=44.5))
ext = s3d.join(ext, s3d.at(s3d.box("extension", BOTTOM_TOP_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=-26, y=-44.5))
ext = s3d.join(ext, s3d.at(s3d.box("extension", BOTTOM_TOP_TAB_WIDTH, UPPER_EXTENSION_HEIGHT, PLATE_THICKNESS), x=26, y=-44.5))
s3d.join(part, tabs, ext)
slot = s3d.at(s3d.extrude("slot tool", s3d.slot(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS * 3), y=SLOT_CENTER_Y, z=-PLATE_THICKNESS)
s3d.cut(part, slot)