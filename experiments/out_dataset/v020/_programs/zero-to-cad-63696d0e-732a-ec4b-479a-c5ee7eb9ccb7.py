import sand3d as s3d

LEG1_LENGTH = 80.0
LEG2_LENGTH = 60.0
THICKNESS = 20.0
HEIGHT = 15.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 5.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 10.0
FILLET_RADIUS = 3.0
CHAMFER = 0.5

base = s3d.extrude("L bracket", s3d.poly([(0, 0), (LEG1_LENGTH, 0), (LEG1_LENGTH, THICKNESS), (LEG1_LENGTH - THICKNESS, THICKNESS), (LEG1_LENGTH - THICKNESS, LEG2_LENGTH - THICKNESS), (0, LEG2_LENGTH - THICKNESS)]), HEIGHT)
rib_count = int((LEG2_LENGTH - 2 * THICKNESS) / RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=LEG1_LENGTH + RIB_DEPTH / 2, y=THICKNESS / 2, z=(HEIGHT - RIB_HEIGHT) / 2))
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((LEG1_LENGTH / 2 + THICKNESS / 2, 0, HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.chamfer(base, CHAMFER, angle=30)
