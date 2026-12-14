import sand3d as s3d

LEFT_X = -24.25
RIGHT_X = 68.81
SHOULDER_X = 6.0
BASE_Y = 0.0
TOP_Y = 68.46
LEDGE_Y = 56.69
INNER_TOE_X = 54.96
BASE_HEIGHT = 132.08
CUT_DEPTH = 110.998
BASE_THICKNESS = BASE_HEIGHT - CUT_DEPTH
HOLE_RADIUS = 10.95
HOLE_DEPTH = 77.47
HOLE_CENTER_Y = 30.0
HOLE_CENTER_Z = BASE_HEIGHT / 2.0
CENTER_X = (LEFT_X + RIGHT_X) / 2
CENTER_Y = TOP_Y / 2

foot_profile = s3d.poly([
    (LEFT_X - CENTER_X, BASE_Y - CENTER_Y),
    (LEFT_X - CENTER_X, TOP_Y - CENTER_Y),
    (SHOULDER_X - CENTER_X, TOP_Y - CENTER_Y),
    (RIGHT_X - CENTER_X, BASE_Y - CENTER_Y),
])
foot = s3d.extrude("Foot", foot_profile, BASE_THICKNESS)
column_profile = s3d.poly([
    (LEFT_X - CENTER_X, BASE_Y - CENTER_Y),
    (LEFT_X - CENTER_X, LEDGE_Y - CENTER_Y),
    (SHOULDER_X - CENTER_X, LEDGE_Y - CENTER_Y),
    (INNER_TOE_X - CENTER_X, BASE_Y - CENTER_Y),
])
column = s3d.extrude("Column", column_profile, BASE_HEIGHT - BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.hole(column, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((LEFT_X - CENTER_X, HOLE_CENTER_Y - CENTER_Y, HOLE_CENTER_Z), normal=(1, 0, 0), up=(0, 0, 1)))