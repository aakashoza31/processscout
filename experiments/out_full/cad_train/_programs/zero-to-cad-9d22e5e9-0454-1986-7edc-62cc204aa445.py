import sand3d as s3d

LEG_LONG = 20.0
LEG_SHORT = 10.0
LEG_WIDTH = 8.0
THICKNESS = 4.0
FILLET_RADIUS = 5.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 2.0
NUM_HOLES = 4
EDGE_CLEARANCE = 2.0
GUSSET_THICKNESS = 2.0

base = s3d.extrude("LBracket", s3d.poly([
    (-LEG_LONG / 2, -LEG_WIDTH / 2),
    (LEG_LONG / 2, -LEG_WIDTH / 2),
    (LEG_LONG / 2, LEG_WIDTH / 2),
    (LEG_WIDTH / 2, LEG_WIDTH / 2),
    (LEG_WIDTH / 2, LEG_SHORT + LEG_WIDTH / 2),
    (-LEG_WIDTH / 2, LEG_SHORT + LEG_WIDTH / 2),
    (-LEG_WIDTH / 2, LEG_WIDTH / 2),
    (-LEG_LONG / 2, LEG_WIDTH / 2),
]), THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side", angle=25)
hole_spacing = (LEG_LONG - 2 * EDGE_CLEARANCE) / (NUM_HOLES - 1)
hole_frames = s3d.grid(NUM_HOLES, 1, hole_spacing).move(x=EDGE_CLEARANCE + (NUM_HOLES - 1) * hole_spacing / 2, y=THICKNESS / 2)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
gusset = s3d.extrude("Gusset", s3d.poly([
    (0, LEG_WIDTH),
    (GUSSET_THICKNESS, LEG_WIDTH + GUSSET_THICKNESS),
    (GUSSET_THICKNESS, LEG_WIDTH),
]), THICKNESS)
s3d.join(base, gusset)