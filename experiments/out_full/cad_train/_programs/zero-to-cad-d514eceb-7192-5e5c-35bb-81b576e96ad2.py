import sand3d as s3d

BRACKET_WIDTH = 60
BRACKET_HEIGHT = 80
BRACKET_THICKNESS = 5
LIP_HEIGHT = 15
LIP_OUTER_WIDTH = 80
LIP_DEPTH = 30
FILLET_RADIUS = 2
HOLE_DIAMETER = 5

plate = s3d.box("WallMountBracket", BRACKET_THICKNESS, BRACKET_WIDTH, BRACKET_HEIGHT)
s3d.fillet(plate, FILLET_RADIUS)
plate = s3d.at(plate, x=-15)
lip_profile = s3d.poly([(-BRACKET_WIDTH / 2, 0), (BRACKET_WIDTH / 2, 0), (LIP_OUTER_WIDTH / 2, LIP_HEIGHT), (-LIP_OUTER_WIDTH / 2, LIP_HEIGHT)])
lip = s3d.extrude("Lip", lip_profile, LIP_DEPTH)
lip = s3d.at(lip, rx=90, rz=90, x=-12.5, z=40)
s3d.join(plate, lip)
face = s3d.Frame((-17.5, 0, 40), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 3, 0, 20, on=face), depth=BRACKET_THICKNESS + LIP_DEPTH)