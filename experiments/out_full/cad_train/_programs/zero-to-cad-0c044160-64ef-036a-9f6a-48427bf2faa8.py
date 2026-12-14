import sand3d as s3d
LEG_WIDTH = 20.0
LEG_LENGTH = 80.0
BAR_THICKNESS = 5.0
EXTRUDE_DEPTH = 10.0
HOLE_DIAMETER = 6.0
MARGIN = 5.0
CHAMFER_DISTANCE = 1.0
HOLES_PER_LEG = 8
SPACING = (LEG_LENGTH + BAR_THICKNESS - 2 * MARGIN) / (HOLES_PER_LEG - 1)
part = s3d.extrude("L-shaped bar", s3d.poly([(-42.5, -12.5), (-22.5, -12.5), (-22.5, -7.5), (42.5, -7.5), (42.5, 7.5), (-37.5, 7.5), (-37.5, 12.5), (-42.5, 12.5)]), EXTRUDE_DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLES_PER_LEG, 1, SPACING).move(y=-2.5))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(3, 1, SPACING).move(x=-32.5, y=3.2))
s3d.chamfer(part, CHAMFER_DISTANCE)