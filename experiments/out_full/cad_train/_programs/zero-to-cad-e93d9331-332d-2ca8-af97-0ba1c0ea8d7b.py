import sand3d as s3d

OUTER_D = 80.0
INNER_D = 30.0
THICKNESS = 15.0
KEY_W = 8.0
SET_SCREW_D = 5.0
CHAMFER = 1.0
TAB_W = 12.0
TAB_L = 20.0
SET_ANGLE = 0.0
SET_SPACING = 180.0

part = s3d.extrude("Part", s3d.circle(OUTER_D), THICKNESS)
s3d.chamfer(part, CHAMFER, angle=30)
tab = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_L, TAB_W), THICKNESS), x=OUTER_D / 2 - TAB_L / 2)
s3d.join(part, tab)
s3d.hole(part, INNER_D)
keyway = s3d.at(s3d.extrude("Keyway cutter", s3d.rect(INNER_D + 2.0, KEY_W), THICKNESS + 2 * (THICKNESS / 2)), z=-THICKNESS / 2)
s3d.cut(part, keyway)
s3d.hole(part, SET_SCREW_D, on=s3d.ring(2, OUTER_D / 2 - THICKNESS / 2, start=SET_ANGLE, angle=SET_SPACING))