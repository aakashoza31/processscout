import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 100.0
BASE_THICKNESS = 12.0
GROOVE_WIDTH = 20.0
GROOVE_DEPTH = 8.0
STAR_POINTS = 5
STAR_OUTER_RADIUS = 6.0
STAR_INNER_RADIUS = 3.0
STAR_SPACING = 15.0
STAR_CHAMFER = 0.5

base = s3d.box("BasePlate", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
groove = s3d.at(s3d.box("GrooveCutter", GROOVE_DEPTH + BASE_THICKNESS, GROOVE_WIDTH, BASE_THICKNESS * 2), x=BASE_WIDTH / 2 - GROOVE_DEPTH / 2)
s3d.cut(base, groove)
# Alternating outer and inner vertices of the five-point star, rounded to 0.01 mm.
star_outline = [(6,0),(2.43,1.76),(1.85,5.71),(-0.93,2.85),(-4.85,3.53),(-3,0),(-4.85,-3.53),(-0.93,-2.85),(1.85,-5.71),(2.43,-1.76)]
star = s3d.extrude("StarCutter", s3d.poly(star_outline), BASE_WIDTH + 12, both=True)
star = s3d.at(star, ry=90)
# Cut centers follow the source's six equal-spaced y and z coordinates.
star_frames = [s3d.Frame((0,-42.5,-36.5)), s3d.Frame((0,-27.5,-21.5)), s3d.Frame((0,-12.5,-6.5)), s3d.Frame((0,2.5,8.5)), s3d.Frame((0,17.5,23.5)), s3d.Frame((0,32.5,38.5))]
stars = s3d.at(star, on=star_frames)
s3d.cut(base, stars)
s3d.chamfer(base, STAR_CHAMFER, angle=30)
