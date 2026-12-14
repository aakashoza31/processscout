import sand3d as s3d

LEAF_WIDTH = 80
LEAF_HEIGHT = 60
LEAF_THICKNESS = 8
RIB_BASE = 6
RIB_HEIGHT = 4
OVERLAP = 1
CLEARANCE_DIAMETER = 12
MOUNTING_HOLE_DIA = 5
MOUNTING_HOLE_OFFSET_X = LEAF_WIDTH / 2 - 10
MOUNTING_HOLE_OFFSET_Y = LEAF_HEIGHT / 2 - 10
CHAMFER_DISTANCE = 1

leaf = s3d.extrude("leaf", s3d.rect(LEAF_WIDTH, LEAF_HEIGHT, chamfer=CHAMFER_DISTANCE), LEAF_THICKNESS)
rib_outer_width = LEAF_WIDTH + 2 * RIB_BASE
rib_outer_height = LEAF_HEIGHT + 2 * RIB_BASE
rib_start_z = LEAF_THICKNESS - OVERLAP
rib_depth = RIB_HEIGHT + OVERLAP
rib_outer = s3d.at(s3d.box("rib outer", rib_outer_width, rib_outer_height, rib_depth), z=rib_start_z)
rib_opening = s3d.at(s3d.box("rib opening", LEAF_WIDTH, LEAF_HEIGHT, RIB_HEIGHT), z=rib_start_z)
s3d.cut(rib_outer, rib_opening)
s3d.join(leaf, rib_outer)
s3d.hole(leaf, CLEARANCE_DIAMETER)
hole_frames = s3d.grid(2, 2, 2 * MOUNTING_HOLE_OFFSET_X, 2 * MOUNTING_HOLE_OFFSET_Y)
s3d.hole(leaf, MOUNTING_HOLE_DIA, on=hole_frames)
s3d