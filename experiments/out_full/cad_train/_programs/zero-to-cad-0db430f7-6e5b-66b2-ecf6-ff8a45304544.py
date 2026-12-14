import sand3d as s3d

WIDTH = 80
DEPTH = 50
HEIGHT = 20
CHAMFER_SIZE = 0.4
WALL_THICKNESS = 1.5

outer = s3d.extrude("Hollow chamfered box", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)
opening = s3d.at(s3d.extrude("opening", s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), HEIGHT + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(outer, opening)
s3d.chamfer(outer, CHAMFER_SIZE)