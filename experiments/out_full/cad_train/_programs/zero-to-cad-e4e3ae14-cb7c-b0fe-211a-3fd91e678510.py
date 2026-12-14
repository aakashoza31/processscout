import sand3d as s3d

LEG1_LENGTH = 80.0
LEG2_LENGTH = 60.0
THICKNESS = 10.0
RELIEF_WIDTH = 15.0
RELIEF_HEIGHT = 15.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 7.5
CBORE_DEPTH = 3.0
HOLE_OFFSET_X = 30.0
CHAMFER_DIST = 1.0

leg1 = s3d.box("Leg 1", LEG1_LENGTH, THICKNESS, THICKNESS)
leg2 = s3d.box("Leg 2", THICKNESS, LEG2_LENGTH, THICKNESS)
s3d.join(leg1, leg2)
relief = s3d.extrude("Relief", s3d.poly([(0, 0), (RELIEF_WIDTH, 0), (0, RELIEF_HEIGHT)]), THICKNESS / 2)
relief = s3d.at(relief, z=THICKNESS / 2)
s3d.cut(leg1, relief)
hole_y = -LEG1_LENGTH / 2 + HOLE_OFFSET_X
hole_frame = s3d.Frame((THICKNESS / 2, hole_y, THICKNESS / 2), normal=(1, 0, 0))
s3d.hole(leg1, HOLE_DIAMETER, on=hole_frame, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.chamfer(leg1, CHAMFER_DIST, edges="side")