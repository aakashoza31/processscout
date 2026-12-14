import sand3d as s3d

BASE_RADIUS = 15.875
BASE_HEIGHT = 31.75
LUG_HALF_WIDTH = BASE_RADIUS
LUG_BOTTOM = BASE_HEIGHT
LUG_ARC_CENTER_Z = 31.75
LUG_TOP = LUG_ARC_CENTER_Z + LUG_HALF_WIDTH
LUG_THICKNESS = 12.7
HOLE_RADIUS = 3.175
HOLE_CENTER_Z = 38.1
SEGMENTS = 96

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
profile = s3d.poly([(-LUG_HALF_WIDTH, 0), (LUG_HALF_WIDTH, 0), s3d.arc(center=(0, 0), r=LUG_HALF_WIDTH, start=0, end=180)])
lug = s3d.extrude("lug", profile, LUG_THICKNESS)
lug = s3d.at(lug, y=LUG_THICKNESS / 2, z=LUG_BOTTOM, rx=90)
base = s3d.join(base, lug)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, HOLE_CENTER_Z), normal=(0, -1, 0)), depth=LUG_THICKNESS + 2)
