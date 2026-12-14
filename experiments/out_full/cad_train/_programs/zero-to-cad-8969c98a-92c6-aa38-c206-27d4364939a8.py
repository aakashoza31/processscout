import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 12.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 10.0
THICKNESS = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 15.0
HOLES_PER_LEG = 4
CLEARANCE_EDGE = 5.0

body = s3d.extrude("Bracket", s3d.poly([(0, 0), (LEG_LENGTH, 0), (LEG_LENGTH, LEG_WIDTH), (LEG_WIDTH + RIB_WIDTH, LEG_WIDTH), (LEG_WIDTH + RIB_WIDTH, LEG_WIDTH + RIB_HEIGHT), (LEG_WIDTH, LEG_WIDTH + RIB_HEIGHT), (LEG_WIDTH, LEG_WIDTH), (0, LEG_WIDTH)]), THICKNESS)
body = s3d.at(body, x=-LEG_LENGTH / 2, y=-(LEG_WIDTH + RIB_HEIGHT) / 2)
body = s3d.chamfer(body, CHAMFER_SIZE, angle=1.0)
center_offset = (LEG_LENGTH - 2 * CLEARANCE_EDGE - HOLE_SPACING * (HOLES_PER_LEG - 1)) / 2
hole_center = LEG_LENGTH / 2 - center_offset
hole_positions = [hole_center + (i - (HOLES_PER_LEG - 1) / 2) * HOLE_SPACING for i in range(HOLES_PER_LEG)]
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((x - LEG_LENGTH / 2, -((LEG_WIDTH + RIB_HEIGHT) / 2) + LEG_WIDTH / 2, THICKNESS / 2), (0, 1, 0)) for x in hole_positions])
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((-LEG_LENGTH / 2 + LEG_WIDTH / 2, y - (LEG_WIDTH + RIB_HEIGHT) / 2, THICKNESS / 2), (1, 0, 0)) for y in hole_positions])