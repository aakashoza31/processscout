import sand3d as s3d

WIDTH = 80.0
DEPTH = 20.0
THICKNESS = 5.0
FILLET_RADIUS = 1.5
CHAMFER_DIST = 0.8
GUSSET_HEIGHT = 12.0
GUSSET_THICKNESS = 3.0
HOLE_DIAMETER = 4.0

base = s3d.box("Base", WIDTH, DEPTH, THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, 40.0))
gusset_profile = s3d.poly([(0, 0), (0, GUSSET_HEIGHT), (GUSSET_THICKNESS, GUSSET_HEIGHT)])
gusset = s3d.extrude("Gusset", gusset_profile, GUSSET_THICKNESS, on=s3d.Frame((-WIDTH / 2, DEPTH / 2 - GUSSET_THICKNESS, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.join(base, gusset)