import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 2.0
CUT_DEPTH = THICKNESS
SPLINE_DEPTH = 5.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
TAP_DIAMETER = 4.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("folding plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
edge_cut = s3d.extrude("spline edge cutter", s3d.poly([
    (-LENGTH / 2 - THICKNESS, -WIDTH / 2),
    (-LENGTH / 2, -WIDTH / 2),
    (-LENGTH / 2, -10.0),
    s3d.spline([
        (-SPLINE_DEPTH, -10.0),
        (-SPLINE_DEPTH - 1.0, -5.0),
        (-SPLINE_DEPTH, 0.0),
        (-SPLINE_DEPTH - 1.0, 5.0),
        (-SPLINE_DEPTH, 10.0),
    ]),
    (-LENGTH / 2, WIDTH / 2),
    (-LENGTH / 2 - THICKNESS, WIDTH / 2),
]), THICKNESS + 2 * THICKNESS)
s3d.at(edge_cut, z=-THICKNESS)
s3d.cut(base, edge_cut)
tab = s3d.at(s3d.box("folding tab", THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=LENGTH / 2 - THICKNESS / 2, y=0, z=0)
s3d.join(base, tab)
s3d.hole(base, TAP_DIAMETER, depth=THICKNESS + THICKNESS)
s3d.hole(base, TAP_DIAMETER, csk=(COUNTERSINK_DIAMETER, 90.0))
s3d.chamfer(base, CHAMFER_SIZE, angle=20.0)