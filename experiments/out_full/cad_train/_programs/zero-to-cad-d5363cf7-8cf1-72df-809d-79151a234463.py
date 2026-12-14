import sand3d as s3d
import math

SIDE_LENGTH = 80.0
EXTENSION_DEPTH = 20.0
THICKNESS = 8.0
POCKET_WIDTH = 15.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 4.0
CYLINDER_RADIUS = 10.0
CYLINDER_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 25.0
CHAMFER_DIST = 1.0

height = SIDE_LENGTH * math.sqrt(3) / 2
center_y = (height - EXTENSION_DEPTH) / 2 - CHAMFER_DIST * math.sqrt(3) / 4
plate = s3d.extrude("Result", s3d.poly([(-SIDE_LENGTH / 2, -EXTENSION_DEPTH - center_y), (SIDE_LENGTH / 2, -EXTENSION_DEPTH - center_y), (SIDE_LENGTH / 2, -center_y), (0, height - center_y), (-SIDE_LENGTH / 2, -center_y)], chamfer=CHAMFER_DIST), THICKNESS)
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + THICKNESS), x=-SIDE_LENGTH / 2, y=-EXTENSION_DEPTH / 2 - center_y, z=THICKNESS - POCKET_DEPTH)
s3d.cut(plate, pocket)
boss = s3d.at(s3d.cylinder("boss", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), x=0, y=height / 3 - center_y, z=THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(6, HOLE_PATTERN_RADIUS).move(y=height / 3 - center_y))