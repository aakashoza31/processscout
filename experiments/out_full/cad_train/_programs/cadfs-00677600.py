import sand3d as s3d

OUTER_WIDTH = 20.0
OUTER_DEPTH = 10.0
OUTER_HEIGHT = 10.0
CAVITY_WIDTH = 14.0
CAVITY_DEPTH = 4.0
CAVITY_DEPTH_CUT = 4.0
TAB_HALF_WIDTH = 1.5
TAB_CHORD_Y = -2.0
TAB_ARC_MID_Y = -0.4
TAB_HEIGHT = 2.0
BOOLEAN_OVERLAP = 0.001

base = s3d.box("OuterSolid", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.pocket(base, s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH), depth=CAVITY_DEPTH_CUT, on=base.face("top").move(y=0, z=0))
arc = s3d.arc(center=(0, -1.85), r=1.85, start=54.25, end=125.75)
profile = s3d.poly([(-TAB_HALF_WIDTH, TAB_CHORD_Y), (TAB_HALF_WIDTH, TAB_CHORD_Y), arc])
tab = s3d.extrude("RaisedArc", profile, TAB_HEIGHT + BOOLEAN_OVERLAP)
s3d.at(tab, z=OUTER_HEIGHT - CAVITY_DEPTH_CUT - BOOLEAN_OVERLAP)
s3d.join(base, tab)