import sand3d as s3d

X_LEFT = -45.15
X_INNER_LEFT = -19.75
X_INNER_RIGHT = 5.65
X_RIGHT = 31.05
Y_TOP = 67.38
Y_UPPER_STEP = 29.28
Y_LOWER_STEP = -21.52
Y_BOTTOM = -73.61
HEIGHT = 63.5
WEDGE_DEPTH = 25.4
SMALL_HEIGHT = 0.955

X_CENTRE = (X_LEFT + X_RIGHT) / 2
Y_CENTRE = (Y_BOTTOM + Y_TOP) / 2

base = s3d.extrude("Solid", s3d.poly([
    (X_LEFT-X_CENTRE, Y_TOP-Y_CENTRE),
    (X_RIGHT-X_CENTRE, Y_TOP-Y_CENTRE),
    (X_RIGHT-X_CENTRE, Y_UPPER_STEP-Y_CENTRE),
    (X_INNER_RIGHT-X_CENTRE, Y_UPPER_STEP-Y_CENTRE),
    (X_INNER_RIGHT-X_CENTRE, Y_LOWER_STEP-Y_CENTRE),
    (X_INNER_LEFT-X_CENTRE, Y_LOWER_STEP-Y_CENTRE),
    (X_INNER_LEFT-X_CENTRE, Y_UPPER_STEP-Y_CENTRE),
    (X_LEFT-X_CENTRE, Y_UPPER_STEP-Y_CENTRE),
]), HEIGHT)

right_frame = s3d.Frame((X_INNER_RIGHT-X_CENTRE, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
right_wedge = s3d.extrude("RightWedge", s3d.poly([
    (Y_LOWER_STEP-Y_CENTRE, 0),
    (Y_UPPER_STEP-Y_CENTRE, 0),
    (Y_UPPER_STEP-Y_CENTRE, HEIGHT),
]), WEDGE_DEPTH, on=right_frame)

left_tip_frame = s3d.Frame((X_INNER_RIGHT-X_CENTRE-WEDGE_DEPTH, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
left_tip_wedge = s3d.extrude("LeftTipWedge", s3d.poly([
    (Y_BOTTOM-Y_CENTRE, 0),
    (Y_LOWER_STEP-Y_CENTRE, SMALL_HEIGHT),
    (Y_LOWER_STEP-Y_CENTRE, HEIGHT),
]), WEDGE_DEPTH, on=left_tip_frame)

left_frame = s3d.Frame((X_INNER_LEFT-X_CENTRE, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
left_wedge = s3d.extrude("LeftWedge", s3d.poly([
    (-Y_LOWER_STEP-Y_CENTRE, 0),
    (-Y_UPPER_STEP-Y_CENTRE, 0),
    (-Y_UPPER_STEP-Y_CENTRE, HEIGHT),
]), WEDGE_DEPTH, on=left_frame)

s3d.join(base, right_wedge, left_tip_wedge, left_wedge)
