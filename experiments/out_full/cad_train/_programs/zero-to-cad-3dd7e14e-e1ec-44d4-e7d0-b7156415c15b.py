import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 30.0
RIB_DEPTH = 2.0
RIB_SPACING_X = 12.0
RIB_SPACING_Y = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
MOUNT_HOLE_COUNT = 3
CHAMFER = 0.8
LIP_HEIGHT = 2.0
LIP_THICKNESS = 2.0

base = s3d.at(s3d.extrude("ShellPanel", s3d.rect(WIDTH, HEIGHT), THICKNESS), z=RIB_DEPTH)
s3d.chamfer(base, CHAMFER)
lip = s3d.at(s3d.box("Front lip", WIDTH, LIP_THICKNESS, LIP_HEIGHT), y=HEIGHT / 2 - LIP_THICKNESS / 2, z=RIB_DEPTH)
s3d.join(base, lip)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(MOUNT_HOLE_COUNT, 1, MOUNT_HOLE_SPACING).move(y=HEIGHT / 2 - THICKNESS / 2))
ribs = s3d.at(s3d.box("Back rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH + 0.01), on=s3d.grid(5, 1, RIB_WIDTH + RIB_SPACING_X).move(x=-1, y=-HEIGHT / 2 + RIB_HEIGHT / 2), z=0)
s3d.join(base, ribs)