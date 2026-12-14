import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 6.0
CSK_DIAMETER = 12.0
CSK_ANGLE = 80.0
HOLE_CENTER_OFFSET = 15.0
SHOULDER_RADIUS = 2.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
RIB_COUNT = int((LEAF_LENGTH - 20) // RIB_SPACING)
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
# Sampled tangent-round plan outline: 0.01 mm point precision; front shoulders
# have radius SHOULDER_RADIUS and each clipped corner has run CHAMFER_SIZE.
leaf_outline = [
    (-13.20, -40.00), (13.20, -40.00), (14.61, -39.41), (15.00, -38.00),
    (15.00, 39.20), (14.20, 40.00), (-14.20, 40.00), (-15.00, 39.20),
    (-15.00, -38.00), (-14.61, -39.41)
]
leaf = s3d.extrude("Leaf", s3d.poly(leaf_outline), LEAF_THICKNESS)
s3d.hole(leaf, HOLE_DIAMETER, on=(0, LEAF_LENGTH / 2 - HOLE_CENTER_OFFSET), csk=(CSK_DIAMETER, CSK_ANGLE))