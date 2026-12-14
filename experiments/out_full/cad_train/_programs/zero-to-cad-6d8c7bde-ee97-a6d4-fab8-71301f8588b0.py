import sand3d as s3d
LEAF_LENGTH = 60.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
ARM_LENGTH = 15.0
ARM_WIDTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
FILLET_RADIUS = 1.0
LEAF_BODY_LEN = LEAF_LENGTH - ARM_LENGTH
leaf = s3d.extrude("Leaf", s3d.poly([(-30, -15), (14, -15), s3d.tangent_arc((15, -14)), s3d.arc(center=(15, 0), r=15, start=-90, end=90), s3d.tangent_arc((14, 15)), (-30, 15), (-30, -15)], fillet=FILLET_RADIUS), LEAF_THICKNESS)
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.Frame((-10, 0, 0)))