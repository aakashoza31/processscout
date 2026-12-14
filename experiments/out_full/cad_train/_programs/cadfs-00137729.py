import sand3d as s3d

WIDTH = 20.0
HEIGHT = 10.0
EXTRUSION_DEPTH = 10.0
HOLE_RADIUS = 3.75
HOLE_DEPTH = 5.0

part = s3d.box("Part", WIDTH, HEIGHT, EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, EXTRUSION_DEPTH)))