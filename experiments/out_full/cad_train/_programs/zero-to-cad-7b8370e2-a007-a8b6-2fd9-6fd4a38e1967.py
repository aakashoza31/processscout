import sand3d as s3d

WIDTH = 80.0
DEPTH = 20.0
THICKNESS = 6.0
GUSSET_HEIGHT = 30.0
GUSSET_THICKNESS = 4.0
HOLE_SPACING = 50.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.5
CBORE_DEPTH = 4.0
CHAMFER = 1.0

base = s3d.box("Bracket", WIDTH, DEPTH, THICKNESS)
base = s3d.at(base, x=-WIDTH / 8)
profile = s3d.poly([(0, 0), (0, GUSSET_THICKNESS), (-GUSSET_HEIGHT, 0)])
gusset = s3d.extrude("Gusset", profile, WIDTH / 2, both=True)
gusset = s3d.at(gusset, x=WIDTH / 2 - WIDTH / 8, ry=90)
s3d.join(base, gusset)
s3d.chamfer(base, CHAMFER)
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=[(-HOLE_SPACING / 2 - WIDTH / 8, 0), (HOLE_SPACING / 2 - WIDTH / 8, 0)])