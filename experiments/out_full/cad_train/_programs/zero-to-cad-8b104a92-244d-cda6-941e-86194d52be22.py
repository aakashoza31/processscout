import sand3d as s3d

LEG_LONG = 70.0
LEG_SHORT = 40.0
BRACKET_WIDTH = 20.0
BRACKET_THICKNESS = 12.0
CLEARANCE_HOLE_DIAMETER = 10.0
INNER_FILLET_RADIUS = 5.0
RIB_THICKNESS = 4.0

base_profile = s3d.poly([(-35, -8), (35, -8), (35, 4), (5, 4), (5, 7), s3d.arc(center=(0, 7), r=INNER_FILLET_RADIUS, start=0, end=90), (-35, 12)])
bracket = s3d.extrude("bracket", base_profile, BRACKET_THICKNESS, on=s3d.Frame((0, 0, 6)))
rib = s3d.at(s3d.extrude("rib", s3d.rect(LEG_LONG, RIB_THICKNESS), BRACKET_THICKNESS), y=-10)
s3d.join(bracket, rib)
s3d.hole(bracket, CLEARANCE_HOLE_DIAMETER, on=(-15, 2))