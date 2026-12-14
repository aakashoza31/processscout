import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_EDGE_DISTANCE = 10.0
RIB_WIDTH = 8.0
RIB_OFFSET = 4.0

horizontal = s3d.extrude("horizontal_leg", s3d.rect(LEG_LENGTH, LEG_WIDTH), THICKNESS)
vertical = s3d.extrude("vertical_leg", s3d.rect(LEG_WIDTH, LEG_LENGTH), THICKNESS)
plate = s3d.join(horizontal, vertical)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING).move(x=LEG_LENGTH / 2, y=LEG_WIDTH / 2))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING).move(x=LEG_WIDTH / 2, y=LEG_LENGTH / 2).turn(rz=90))