import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
HEIGHT = 8.0
THICKNESS = 2.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 3.0
HOLE_SPACING = 45.0
HOLE_OFFSET = 10.0
HOLE_DIAMETER = 4.5
CHAMFER = 0.8

shell = s3d.extrude("shell", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * THICKNESS, DEPTH - 2 * THICKNESS, HEIGHT - 2 * THICKNESS), z=THICKNESS)
s3d.cut(shell, cavity)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=THICKNESS)
s3d.join(shell, rib)
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET))