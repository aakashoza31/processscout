import sand3d as s3d

HALF_WIDTH = 6.0
HALF_DEPTH = 4.5
BASE_THICKNESS = 3.0
EAR_INNER_X = 3.0
EAR_HEIGHT = 9.0
EAR_RADIUS = HALF_DEPTH
BASE_HOLE_RADIUS = 1.6
EAR_HOLE_RADIUS = 1.3
EAR_ARC_CENTER_Z = BASE_THICKNESS + EAR_HEIGHT - EAR_RADIUS

base = s3d.box("Clevis", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BASE_THICKNESS)
profile = s3d.poly([(-HALF_DEPTH, 0), (HALF_DEPTH, 0), (HALF_DEPTH, EAR_ARC_CENTER_Z - BASE_THICKNESS), s3d.arc(center=(0, EAR_ARC_CENTER_Z - BASE_THICKNESS), r=EAR_RADIUS, start=0, end=180), (-HALF_DEPTH, 0)])
left = s3d.extrude("LeftEar", profile, HALF_WIDTH - EAR_INNER_X, on=s3d.Frame((-HALF_WIDTH, 0, BASE_THICKNESS), normal=(1, 0, 0), up=(0, 0, 1)))
right = s3d.extrude("RightEar", profile, HALF_WIDTH - EAR_INNER_X, on=s3d.Frame((EAR_INNER_X, 0, BASE_THICKNESS), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(base, left, right)
s3d.hole(base, 2 * BASE_HOLE_RADIUS)
hole_frames = [s3d.Frame((-(HALF_WIDTH + EAR_INNER_X) / 2, 0, BASE_THICKNESS + EAR_HEIGHT), normal=(1, 0, 0)), s3d.Frame(((HALF_WIDTH + EAR_INNER_X) / 2, 0, BASE_THICKNESS + EAR_HEIGHT), normal=(1, 0, 0))]
s3d.hole(base, 2 * EAR_HOLE_RADIUS, depth=2 * HALF_WIDTH, on=hole_frames)