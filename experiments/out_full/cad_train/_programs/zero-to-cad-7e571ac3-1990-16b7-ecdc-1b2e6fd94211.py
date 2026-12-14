import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 8
NOSE_RADIUS = 6
NOSE_LENGTH = 20
POCKET_WIDTH = 10
POCKET_LENGTH = 40
POCKET_DEPTH = LEAF_THICKNESS / 2
CHAMFER_DIST = 1.5
HOLE_DIAMETER = 5
RIB_WIDTH = 4
RIB_HEIGHT = 2
RIB_SPACING = 15

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER_DIST), LEAF_THICKNESS)
nose = s3d.at(s3d.cylinder("Nose", NOSE_RADIUS * 2, NOSE_LENGTH + NOSE_RADIUS), x=LEAF_LENGTH / 2 - NOSE_RADIUS, ry=90)
s3d.join(leaf, nose)
s3d.pocket(leaf, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=leaf.face("top"))
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)))
rib_length = LEAF_WIDTH - 2 * CHAMFER_DIST
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT)
s3d.join(leaf, s3d.at(rib, x=-LEAF_LENGTH / 2 + RIB_SPACING, z=-RIB_HEIGHT))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT)
s3d.join(leaf, s3d.at(rib, x=-LEAF_LENGTH / 2 + 3 * RIB_SPACING, z=-RIB_HEIGHT))