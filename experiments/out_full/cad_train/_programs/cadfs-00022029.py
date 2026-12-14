import sand3d as s3d

X_LENGTH = 360.0
END_CUT_LENGTH = 25.4
ADDED_START = X_LENGTH - 335.28
Y_LEFT = -25.23
Y_INNER = -4.6
Y_RIGHT = 0.165
Z_BOTTOM = 14.25
Z_STEP = 19.02
Z_TOP = 39.65
RAIL_Y_LEFT = 3.12
RAIL_Y_RIGHT = 25.23
RAIL_Z_BOTTOM = 36.48

section = s3d.Frame((0, 0, Z_BOTTOM), normal=(1, 0, 0), up=(0, 0, 1))
main_body = s3d.extrude("MainBody", s3d.poly([(Y_LEFT, 0), (Y_RIGHT, 0), (Y_RIGHT, Z_TOP-Z_BOTTOM), (Y_INNER, Z_TOP-Z_BOTTOM), (Y_INNER, Z_STEP-Z_BOTTOM), (Y_LEFT, Z_STEP-Z_BOTTOM)]), X_LENGTH, both=True, on=section)
recess = s3d.at(s3d.box("EndRecess", Y_RIGHT-Y_LEFT, Z_TOP-Z_BOTTOM, END_CUT_LENGTH), x=-X_LENGTH/2+END_CUT_LENGTH/2, y=(Y_LEFT+Y_RIGHT)/2, z=(Z_BOTTOM+Z_TOP)/2)
s3d.cut(main_body, recess)
rail = s3d.extrude("RaisedRail", s3d.rect(RAIL_Y_RIGHT-RAIL_Y_LEFT, Z_TOP-RAIL_Z_BOTTOM), X_LENGTH-ADDED_START, both=True, on=s3d.Frame((ADDED_START-X_LENGTH/2+(X_LENGTH-ADDED_START)/2, (RAIL_Y_LEFT+RAIL_Y_RIGHT)/2, RAIL_Z_BOTTOM), normal=(1,0,0), up=(0,0,1)))