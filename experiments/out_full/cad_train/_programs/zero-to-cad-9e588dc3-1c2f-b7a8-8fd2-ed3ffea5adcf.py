import sand3d as s3d
VERTICAL_LEG_HEIGHT = 80.0
HORIZONTAL_LEG_LENGTH = 60.0
BRACKET_THICKNESS = 8.0
GUSSET_SIZE = 12.0
HOLE_DIAMETER = 5.0
EDGE_CLEARANCE = 5.0
CHAMFER_DISTANCE = 1.0

main = s3d.extrude("LBracketMain", s3d.poly([(-34.0, -40.0), (-34.0, 40.0), (-26.0, 40.0), (-26.0, -32.0), (34.0, -32.0), (34.0, -40.0)], chamfer=CHAMFER_DISTANCE), BRACKET_THICKNESS, on=s3d.Frame((0, 0, 4)))
gusset = s3d.at(s3d.box("LBracketGusset", GUSSET_SIZE, GUSSET_SIZE, BRACKET_THICKNESS), x=-22.0, y=-28.0, z=0.0)
s3d.join(main, gusset)