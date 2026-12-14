import sand3d as s3d

OUTER_DIA = 80
BORE_DIA = 20
BORE_CHAMFER = 2
THICKNESS = 15
GROOVE1_RADIUS = 55 / 2
GROOVE1_DEPTH = 5
GROOVE2_RADIUS = 40 / 2
GROOVE2_DEPTH = 4
SET_SCREW_DIA = 5
SET_SCREW_HEAD_DIA = 9
SET_SCREW_HEAD_DEPTH = 2
EDGE_CHAMFER = 1

plate = s3d.extrude("parametric_part", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(plate, BORE_DIA, csk=(BORE_DIA + 2 * BORE_CHAMFER, 90))
s3d.pocket(plate, s3d.circle(GROOVE1_RADIUS * 2), depth=GROOVE1_DEPTH, on=plate.face("top"))
s3d.hole(plate, SET_SCREW_DIA, on=(-OUTER_DIA / 4, 0))
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")