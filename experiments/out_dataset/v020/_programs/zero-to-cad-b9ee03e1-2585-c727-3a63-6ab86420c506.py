import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
HEIGHT = 15.0
WALL = 3.0
CHAMFER = 0.5

outer = s3d.extrude("housing", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
inner = s3d.extrude("interior_tool", s3d.rect(WIDTH - 2 * WALL, DEPTH - 2 * WALL, chamfer=CHAMFER), HEIGHT + 2 * WALL)
s3d.cut(outer, inner)
left_half = s3d.at(s3d.box("left_half", WIDTH / 2, DEPTH + 2 * WALL, HEIGHT + 2 * WALL), x=-WIDTH / 4, z=-WALL)
s3d.intersect(outer, left_half)
s3d.transform(outer, x=WIDTH / 4)