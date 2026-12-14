import sand3d as s3d

WALL_WIDTH = 12.7
PART_DEPTH = 25.4
WALL_HEIGHT = 25.4
BASE_THICKNESS = 6.35
BASE_RADIUS = PART_DEPTH / 2
HOLE_DIAMETER = 6.35
WALL_HOLE_HEIGHT = 15.875

base = s3d.extrude("Base", s3d.poly([(-WALL_WIDTH / 2, -PART_DEPTH / 2), (WALL_WIDTH / 2, -PART_DEPTH / 2), s3d.arc(center=(WALL_WIDTH / 2, 0), r=BASE_RADIUS, start=-90, end=90), (-WALL_WIDTH / 2, PART_DEPTH / 2)]), BASE_THICKNESS)
wall = s3d.at(s3d.box("Wall", WALL_WIDTH, PART_DEPTH, WALL_HEIGHT), x=-PART_DEPTH / 2, y=0)
s3d.join(wall, base)
s3d.hole(wall, HOLE_DIAMETER, on=(WALL_WIDTH / 2, 0))
s3d.hole(wall, HOLE_DIAMETER, on=s3d.Frame((-PART_DEPTH / 2, 0, WALL_HOLE_HEIGHT), normal=(1, 0, 0)))