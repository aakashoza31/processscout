import sand3d as s3d
LEG_LENGTH = 80.0
LEG_THICKNESS = 6.0
LEG_WIDTH = 30.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.5
HOLE_DEPTH = LEG_THICKNESS + 0.5
HOLE_OFFSET_START = 15.0
RIB_RADIUS = 4.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 15.0
SLOT_DEPTH = LEG_WIDTH
HOLE_SPACING = (LEG_LENGTH - 2 * HOLE_OFFSET_START) / 3
body = s3d.extrude("L_bracket", s3d.poly([(-15, -40), (15, -40), (15, -34), (-9, -34), (-9, 40), (-15, 40)]), LEG_WIDTH)
s3d.chamfer(body, CHAMFER_SIZE)
rib = s3d.at(s3d.cylinder("Reinforcing_rib", 2 * RIB_RADIUS, LEG_THICKNESS), x=-12, y=-37)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-12, -25, LEG_WIDTH)), s3d.Frame((-12, -40 + HOLE_OFFSET_START + HOLE_SPACING, LEG_WIDTH)), s3d.Frame((-12, -40 + HOLE_OFFSET_START + 2 * HOLE_SPACING, LEG_WIDTH)), s3d.Frame((-12, 25, LEG_WIDTH))])