import sand3d as s3d

BRACKET_WIDTH = 60
BRACKET_HEIGHT = 50
PLATE_THICKNESS = 8
LEG_THICKNESS = 12
BASE_THICKNESS = 12
FILLET_RADIUS = 1

bracket = s3d.extrude("bracket", s3d.rect(BRACKET_WIDTH, BASE_THICKNESS), PLATE_THICKNESS)
leg = s3d.extrude("leg", s3d.rect(LEG_THICKNESS, BRACKET_HEIGHT), PLATE_THICKNESS)
s3d.join(bracket, leg)
rib = s3d.at(s3d.box("rib", LEG_THICKNESS, BRACKET_HEIGHT / 8, PLATE_THICKNESS / 2), x=LEG_THICKNESS / 2, y=BRACKET_HEIGHT / 4, z=PLATE_THICKNESS / 4)
s3d.join(bracket, rib)
s3d.fillet(bracket, FILLET_RADIUS, edges="side")