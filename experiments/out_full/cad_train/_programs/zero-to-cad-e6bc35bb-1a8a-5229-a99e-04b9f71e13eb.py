import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 5.0
HINGE_RADIUS = 8.0
CLEARANCE_DIA = 2.0
CLEARANCE_SPACING = 20.0
CLEARANCE_OFFSET_ALONG = 25.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 1.5
RIB_SPACING = 15.0
RIB_MARGIN = 5.0
POCKET_DEPTH = 2.0
POCKET_MARGIN = 5.0
EDGE_CHAMFER = 0.5

leaf = s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=EDGE_CHAMFER), LEAF_THICKNESS)
num_ribs = int((LEAF_LENGTH - 2 * RIB_MARGIN) / RIB_SPACING)
rib_width = RIB_SPACING * 0.8
rib_length = LEAF_WIDTH - 2 * RIB_MARGIN
forbidden = None
def rib_at(x):
    rib = s3d.extrude("rib", s3d.rect(rib_width, rib_length, chamfer=EDGE_CHAMFER), RIB_HEIGHT)
    return s3d.at(rib, x=x, z=LEAF_THICKNESS)

ribs = [rib_at(-LEAF_LENGTH / 2 + RIB_MARGIN + i * RIB_SPACING + RIB_SPACING / 2) for i in range(num_ribs)]
s3d.join(leaf, ribs)
s3d.hole(leaf, 2 * HINGE_RADIUS)
hole_x = HINGE_RADIUS + CLEARANCE_OFFSET_ALONG
hole_y = CLEARANCE_SPACING / 2
s3d.hole(leaf, CLEARANCE_DIA, on=[(hole_x,hole_y),(hole_x,-hole_y),(-hole_x,hole_y),(-hole_x,-hole_y)])
pocket_width = LEAF_LENGTH - 2 * POCKET_MARGIN
pocket_length = LEAF_WIDTH - 2 * POCKET_MARGIN
pocket_tool = s3d.extrude("underside pocket tool", s3d.rect(pocket_width, pocket_length, chamfer=EDGE_CHAMFER), POCKET_DEPTH + EDGE_CHAMFER)
pocket_tool = s3d.at(pocket_tool, z=-EDGE_CHAMFER)
s3d.cut(leaf, pocket_tool)