import sand3d as s3d

LEG_LENGTH_X = 70
LEG_LENGTH_Y = 50
GUSSET_WIDTH = 15
EXTRUSION_DEPTH = 8
HOLE_DIAMETER = 6
HOLE_OFFSET_Y = 20
CHAMFER_DISTANCE = 1
INNER_FILLET_RADIUS = 3

plate = s3d.extrude("L_gusset", s3d.poly([(-20, -10), (-20, 25), (35, 25), (35, -25), (-20, -25), (-20, -10)]), EXTRUSION_DEPTH)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=45)