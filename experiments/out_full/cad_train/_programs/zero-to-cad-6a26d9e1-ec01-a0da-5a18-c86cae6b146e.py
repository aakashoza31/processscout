import sand3d as s3d

BASE_WIDTH = 70.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 5.0
LEAF_LENGTH = 45.0
LEAF_THICKNESS = 1.2
CLEARANCE_HOLE_DIAMETER = 3.0
CLEARANCE_HOLE_OFFSET = 15.0

leaf_center_x = -BASE_WIDTH / 2 + 5
leaf_exposed_length = LEAF_LENGTH - BASE_HEIGHT
top_face_area = BASE_WIDTH * BASE_HEIGHT + LEAF_THICKNESS * leaf_exposed_length
top_face_center_x = leaf_center_x * LEAF_THICKNESS * leaf_exposed_length / top_face_area
hole_center_x = top_face_center_x - BASE_WIDTH / 2 + CLEARANCE_HOLE_OFFSET

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_HEIGHT), BASE_THICKNESS)
leaf = s3d.at(s3d.extrude("Leaf", s3d.rect(LEAF_THICKNESS, LEAF_LENGTH), BASE_THICKNESS), x=leaf_center_x)
s3d.join(base, leaf)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=(hole_center_x, 0))