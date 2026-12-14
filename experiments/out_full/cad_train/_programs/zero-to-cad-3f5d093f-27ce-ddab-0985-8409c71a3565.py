import sand3d as s3d

LENGTH = 80.0
HEIGHT = 30.0
WIDTH = 20.0
FLANGE_THICKNESS = 4.0
WEB_THICK_TOP = 6.0
WEB_THICK_BOTTOM = 10.0
WALL_THICKNESS = 2.0
INSERT_DIAMETER = 6.0
INSERT_DEPTH = 12.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 8.0

outer = s3d.box("outer", WIDTH, HEIGHT, LENGTH)
inner = s3d.at(s3d.box("inner", WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
shell = s3d.cut(outer, inner)
web = s3d.extrude("web", s3d.poly([(5, 4), (15, 4), (13, 26), (7, 26)]), LENGTH)
result = s3d.intersect(shell, web)
s3d.hole(result, INSERT_DIAMETER, on=(10, 15), depth=INSERT_DEPTH)
result = s3d.transform(result, x=-9, y=-15)