import sand3d as s3d

BASE_RADIUS = 17
BASE_DEPTH = 3
BODY_HALF_WIDTH = 30
BODY_FRONT = -14
BODY_BACK = 16
BODY_HEIGHT = 10
EAR_THICKNESS = 10
EAR_INNER_X = 20
EAR_OUTER_RADIUS = 15
EAR_CENTER_Y = 1
EAR_BASE_Z = BASE_DEPTH + BODY_HEIGHT
EAR_CENTER_Z = 35
EAR_HOLE_RADIUS = 10
CENTER_HOLE_RADIUS = 8.75

base = s3d.cylinder("Base", 2 * BASE_RADIUS, BASE_DEPTH)
bridge = s3d.at(s3d.box("Bridge", 2 * BODY_HALF_WIDTH, BODY_BACK - BODY_FRONT, BODY_HEIGHT), y=(BODY_FRONT + BODY_BACK) / 2, z=BASE_DEPTH)
s3d.join(base, bridge)

profile = s3d.poly([
    (BODY_FRONT, EAR_BASE_Z),
    (BODY_BACK, EAR_BASE_Z),
    (BODY_BACK, EAR_CENTER_Z),
    s3d.arc(center=(EAR_CENTER_Y, EAR_CENTER_Z), r=EAR_OUTER_RADIUS, start=0, end=180),
    (BODY_FRONT, EAR_CENTER_Z),
])
plane = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
ear = s3d.extrude("Ear", profile, EAR_THICKNESS, on=plane)
left = s3d.at(s3d.copy(ear), on=s3d.Frame((-BODY_HALF_WIDTH, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
right = s3d.at(ear, on=s3d.Frame((BODY_HALF_WIDTH - EAR_THICKNESS, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(base, left, right)

s3d.hole(base, 2 * EAR_HOLE_RADIUS, on=[s3d.Frame((-BODY_HALF_WIDTH + EAR_THICKNESS / 2, EAR_CENTER_Y, EAR_CENTER_Z), normal=(1, 0, 0)), s3d.Frame((BODY_HALF_WIDTH - EAR_THICKNESS / 2, EAR_CENTER_Y, EAR_CENTER_Z), normal=(1, 0, 0))])
s3d.hole(base, 2 * CENTER_HOLE_RADIUS, on=(0, 0), depth=BASE_DEPTH + BODY_HEIGHT + 4)