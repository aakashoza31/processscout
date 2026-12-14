import sand3d as s3d

BASE_SIZE = 60
BASE_THICKNESS = 10
CORNER_FILLET = 2
TOP_DIAMETER = 30
TOP_HEIGHT = 8
HOLE_DIAMETER = 4
HOLE_OFFSET = 15
BOTTOM_CHAMFER = 0.5

base = s3d.extrude("Base", s3d.rect(BASE_SIZE, BASE_SIZE, r=CORNER_FILLET), BASE_THICKNESS)
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom")
boss = s3d.at(s3d.cylinder("Boss", TOP_DIAMETER, TOP_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + TOP_HEIGHT, on=s3d.grid(2, 2, HOLE_OFFSET, HOLE_OFFSET))