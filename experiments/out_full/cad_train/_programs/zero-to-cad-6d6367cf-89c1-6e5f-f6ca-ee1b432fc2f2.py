import sand3d as s3d

TEETH_COUNT = 26
MODULE = 3.0
THICKNESS = 10.0
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
PITCH_DIAMETER = MODULE * TEETH_COUNT
PITCH_RADIUS = PITCH_DIAMETER / 2.0
OUTER_RADIUS = PITCH_RADIUS + ADDENDUM
ROOT_RADIUS = PITCH_RADIUS - DEDENDUM
HUB_RADIUS = 12.0
HUB_RECESS_DEPTH = THICKNESS * 0.6
TAB_WIDTH = 10.0
TAB_LENGTH = 5.0
CHAMFER_DIST = 0.5

gear = s3d.cylinder("Gear", ROOT_RADIUS * 2, THICKNESS)
tooth_profile = s3d.poly([(35.04, -3.82), (35.04, 3.82), (42.64, 3.09), (42.64, -3.09)])
teeth = s3d.at(s3d.extrude("Teeth", tooth_profile, THICKNESS), on=s3d.ring(TEETH_COUNT, 0))
s3d.join(gear, teeth)
s3d.hole(gear, HUB_RADIUS * 2, depth=HUB_RECESS_DEPTH, on=gear.face("top"))
tab_profile = s3d.rect(TAB_WIDTH, TAB_LENGTH)
tab = s3d.at(s3d.extrude("Tab", tab_profile, THICKNESS), x=45.25)
tabs = s3d.at(tab, on=s3d.ring(4, 0))
s3d.join(gear, tabs)
s3d.chamfer(gear, CHAMFER_DIST, edges="top")