import sand3d as s3d

LEG_LENGTH = 20.52
THICKNESS = 1.71
HEIGHT = 9.525
HOLE_OFFSET = 15.75
HOLE_RADIUS = 2.15
END_EDGE_RADIUS = 0.794

bracket = s3d.extrude("Bracket", s3d.poly([(-LEG_LENGTH, 0), (0, 0), (0, LEG_LENGTH), (THICKNESS, LEG_LENGTH), (THICKNESS, -THICKNESS), (-LEG_LENGTH, -THICKNESS)]), HEIGHT)
s3d.hole(bracket, HOLE_RADIUS * 2, on=s3d.Frame((-HOLE_OFFSET, -THICKNESS / 2, HEIGHT / 2), normal=(0, 1, 0)))
s3d.hole(bracket, HOLE_RADIUS * 2, on=s3d.Frame((THICKNESS / 2, HOLE_OFFSET, HEIGHT / 2), normal=(1, 0, 0)))
s3d.chamfer(bracket, END_EDGE_RADIUS, edges="all", angle=30)