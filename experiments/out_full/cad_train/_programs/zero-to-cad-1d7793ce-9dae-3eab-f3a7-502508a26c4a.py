import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
ENTRY_WIDTH = 30.0
ENTRY_HEIGHT = 15.0
ENTRY_DEPTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0

base = s3d.box("Base", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
interior = s3d.box("Interior cutter", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + 2 * WALL_THICKNESS)
base = s3d.cut(base, s3d.at(interior, z=-WALL_THICKNESS))
entry_cutter_depth = ENTRY_DEPTH + WALL_THICKNESS
entry = s3d.box("Entry cutter", ENTRY_WIDTH, entry_cutter_depth, ENTRY_HEIGHT)
entry = s3d.at(entry, y=-OUTER_WIDTH / 2 + entry_cutter_depth / 2, z=(OUTER_HEIGHT - ENTRY_HEIGHT) / 2)
base = s3d.cut(base, entry)
rib = s3d.box("Internal rib", RIB_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=WALL_THICKNESS)