import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 6.0
FILLET_RADIUS = 2.5
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING_Z = 20.0
HOLE_OFFSET_Z = 10.0

section = s3d.poly([(-LEG_WIDTH/2, -LEG_WIDTH/2), (LEG_WIDTH/2, -LEG_WIDTH/2), (LEG_WIDTH/2, -LEG_WIDTH/2+THICKNESS), (-LEG_WIDTH/2+THICKNESS, -LEG_WIDTH/2+THICKNESS), (-LEG_WIDTH/2+THICKNESS, LEG_WIDTH/2), (-LEG_WIDTH/2, LEG_WIDTH/2)])
part = s3d.extrude("L_section", section, LEG_LENGTH)
s3d.fillet(part, FILLET_RADIUS, edges="bottom")
s3d.chamfer(part, CHAMFER_SIZE, edges="top")
levels = s3d.grid(1, 4, 0, HOLE_SPACING_Z, on=s3d.bbox(part, "+Y"))
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS, on=levels)
levels = s3d.grid(1, 4, 0, HOLE_SPACING_Z, on=s3d.bbox(part, "+X"))
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS, on=levels)
