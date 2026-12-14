import sand3d as s3d

WIDTH = 60.0
HEIGHT = 100.0
DEPTH = 30.0
SHELL_THICKNESS = 3.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_OFFSET = 2.0

body = s3d.extrude("Body", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_DISTANCE), DEPTH)
triangle = s3d.extrude("Triangular opening", s3d.poly([(0, 0), (WIDTH, 0), (0, HEIGHT / 2)]), DEPTH + 2 * SHELL_THICKNESS, on=s3d.Frame((0, 0, -SHELL_THICKNESS)))
body = s3d.cut(body, triangle)
rib = s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, RIB_WIDTH)
rib = s3d.at(rib, x=-WIDTH / 2 + RIB_OFFSET, y=-HEIGHT / 2 - RIB_WIDTH / 2, z=DEPTH / 2 - RIB_WIDTH / 2)
body = s3d.join(body, rib)
cavity = s3d.extrude("Cavity", s3d.rect(WIDTH - 2 * SHELL_THICKNESS, HEIGHT - 2 * SHELL_THICKNESS, chamfer=max(CHAMFER_DISTANCE - SHELL_THICKNESS, 0)), DEPTH - 2 * SHELL_THICKNESS, on=s3d.Frame((0, 0, SHELL_THICKNESS)))
body = s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HEIGHT / 4))