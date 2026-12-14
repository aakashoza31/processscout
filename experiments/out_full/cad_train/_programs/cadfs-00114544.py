import sand3d as s3d

PLATE_WIDTH = 57.912
PLATE_HEIGHT = 74.5998
PLATE_DEPTH = 7.493
CORNER_RADIUS = 7.366
EDGE_RADIUS = 1.27
HOLE_DIAMETER = 33.724
KEY_WIDTH = 5.08
LEFT_KEY_DEPTH = 1.27
BOTTOM_KEY_DEPTH = 3.48
TOP_KEY_DEPTH = 2.032
CUT_OVERLAP = 2.0
SOURCE_X_LEFT = -8.66
SOURCE_X_RIGHT = 49.25
SOURCE_Y_BOTTOM = -24.68
SOURCE_Y_TOP = 49.92
SOURCE_HOLE_X = 19.82
SOURCE_HOLE_Y = 19.82

hole_x = SOURCE_HOLE_X - (SOURCE_X_LEFT + SOURCE_X_RIGHT) / 2
hole_y = SOURCE_HOLE_Y - (SOURCE_Y_BOTTOM + SOURCE_Y_TOP) / 2
hole_radius = HOLE_DIAMETER / 2
cut_height = PLATE_DEPTH + 2 * CUT_OVERLAP
cut_z = -CUT_OVERLAP

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_DEPTH)
s3d.soften(plate, EDGE_RADIUS)
s3d.hole(plate, HOLE_DIAMETER, on=(hole_x, hole_y))
left_key = s3d.at(s3d.extrude("left key", s3d.rect(LEFT_KEY_DEPTH + CUT_OVERLAP, LEFT_KEY_DEPTH), cut_height), x=hole_x - hole_radius - LEFT_KEY_DEPTH / 2, y=hole_y, z=cut_z)
bottom_key = s3d.at(s3d.extrude("bottom key", s3d.rect(KEY_WIDTH, BOTTOM_KEY_DEPTH + CUT_OVERLAP), cut_height), x=hole_x, y=hole_y - hole_radius - BOTTOM_KEY_DEPTH / 2, z=cut_z)
top_key = s3d.at(s3d.extrude("top key", s3d.rect(KEY_WIDTH, TOP_KEY_DEPTH + CUT_OVERLAP), cut_height), x=hole_x, y=hole_y + hole_radius + TOP_KEY_DEPTH / 2, z=cut_z)
s3d.cut(plate, left_key, bottom_key, top_key)