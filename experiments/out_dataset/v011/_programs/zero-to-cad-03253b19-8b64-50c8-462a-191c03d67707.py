import sand3d as s3d

LEG_LENGTH_X = 70.0
LEG_LENGTH_Y = 50.0
THICKNESS = 8.0
RIB_THICKNESS = THICKNESS
VERTICAL_RIB_WIDTH = 12.0
HORIZONTAL_RIB_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_DEPTH = 5.0
CHAMFER_DISTANCE = 2.0

base = s3d.extrude("Bracket", s3d.poly([(-34, -24), (36, -24), (36, -16), (-26, -16), (-26, 26), (-34, 26)]), THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
vertical_rib = s3d.at(s3d.box("VerticalRib", VERTICAL_RIB_WIDTH, LEG_LENGTH_Y - THICKNESS, RIB_THICKNESS), x=-30, y=5, z=0)
horizontal_rib = s3d.at(s3d.box("HorizontalRib", LEG_LENGTH_X - THICKNESS, HORIZONTAL_RIB_HEIGHT, RIB_THICKNESS), x=5, y=-20, z=0)
s3d.join(base, vertical_rib, horizontal_rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-6, -20), (14, -20), (-30, 4), (-30, 24)])