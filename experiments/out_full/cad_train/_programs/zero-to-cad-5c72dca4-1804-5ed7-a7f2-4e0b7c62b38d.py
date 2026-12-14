import sand3d as s3d

PROFILE_HEIGHT = 80.0
PROFILE_WIDTH = 40.0
WALL_THICKNESS = 2.0
NOTCH_DEPTH = 5.0
NOTCH_HEIGHT = 10.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 6.0

body = s3d.revolve("HollowChannel", [(0, 0), (PROFILE_WIDTH, 0), (PROFILE_WIDTH - NOTCH_DEPTH, NOTCH_HEIGHT), (PROFILE_WIDTH / 2, PROFILE_HEIGHT), (0, PROFILE_HEIGHT)])
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((28, 0, 0), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((24, 0, 0), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((32, 0, 0), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((24, 0, PROFILE_HEIGHT / 3), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((20, 0, PROFILE_HEIGHT / 3), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((28, 0, PROFILE_HEIGHT / 3), normal=(0, 1, 0)))
s3d.chamfer(body, CHAMFER_DISTANCE)