import sand3d as s3d

X_RIGHT = 30.45
X_STEP = 9.95
X_LEFT = -15.55
X_ARC = 0.0164
X_ARC_MID = 14.95
Y_BOTTOM = -26.3
Y_TOP = 38.7
Y_UPPER_STEP = 19.2
Y_LOWER_STEP = -6.8
Y_SLOT_TOP = 7.2
Y_SLOT_BOTTOM = 5.2
Y_ARC_MID = 6.2
THICKNESS = 55.0
LARGE_HOLE_RADIUS = 4.0
SMALL_HOLE_RADIUS = 3.3
LARGE_HOLE_DEPTH = 31.4
SMALL_HOLE_DEPTH = 25.0

part = s3d.extrude("Part", s3d.poly([
    (23.0, -32.5), (23.0, 32.5), (2.5, 32.5),
    (2.5, 12.5), (-23.0, 12.5), (-23.0, 1.0),
    s3d.spline([(7.5, 1.0), (-7.43, 0.0), (7.5, -1.0)]),
    (-23.0, -1.0), (-23.0, -12.5), (2.5, -12.5), (2.5, -32.5)
]), THICKNESS)
s3d.hole(part, 2 * LARGE_HOLE_RADIUS, depth=LARGE_HOLE_DEPTH,
         on=[s3d.Frame((2.5, 12.5, z), normal=(0,-1,0)) for z in (10.0,45.0)])
s3d.hole(part, 2 * SMALL_HOLE_RADIUS, depth=SMALL_HOLE_DEPTH,
         on=[s3d.Frame((-23.0, -15.15, z), normal=(1,0,0)) for z in (10.0,45.0)])
s3d.hole(part, 2 * SMALL_HOLE_RADIUS, depth=SMALL_HOLE_DEPTH,
         on=[s3d.Frame((2.5, 10.35, z), normal=(-1,0,0)) for z in (10.0,45.0)])