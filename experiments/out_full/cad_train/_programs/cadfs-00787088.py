import sand3d as s3d

WIDTH = 84.6
BOTTOM_Y = 22.0
TOP_Y = 6.0
ARC_RADIUS = 22.0
HOLE_DIAMETER = 10.2
HOLE_Y = -0.9
FIRST_HOLE_X = -2.3
HOLE_SPACING = 10.0
LAST_HOLE_X = 35.2
DEPTH = 30.0

profile = s3d.poly([
    s3d.arc(center=(-42.3, -14.0), r=ARC_RADIUS, start=15.8, end=90.0),
    (WIDTH / 2, BOTTOM_Y - 14.0),
    (WIDTH / 2, TOP_Y - 14.0),
])
part = s3d.extrude("ParametricSolid", profile, DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING).move(x=12.7, y=HOLE_Y))
s3d.hole(part, HOLE_DIAMETER, on=(LAST_HOLE_X, HOLE_Y))