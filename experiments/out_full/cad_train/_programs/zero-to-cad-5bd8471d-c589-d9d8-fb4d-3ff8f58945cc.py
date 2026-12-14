import sand3d as s3d

LEG_LENGTH = 80.0
LEG_HEIGHT = 70.0
THICKNESS = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
NUM_HOLES = 4
CHAMFER = 1.0
GUSSET_WIDTH = 8.0

vertical = s3d.at(s3d.box("vertical leg", THICKNESS, LEG_HEIGHT, THICKNESS), y=0)
horizontal = s3d.at(s3d.box("horizontal leg", LEG_LENGTH, THICKNESS, THICKNESS), x=THICKNESS)
base = s3d.join(vertical, horizontal)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, HOLE_SPACING).move(x=THICKNESS / 2))
gusset = s3d.at(s3d.box("gusset", GUSSET_WIDTH, GUSSET_WIDTH, THICKNESS), x=THICKNESS / 2, y=THICKNESS / 2)
s3d.join(base, gusset)
s3d.chamfer(base, CHAMFER, angle=1)
