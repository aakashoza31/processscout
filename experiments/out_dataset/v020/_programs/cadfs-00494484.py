import sand3d as s3d

BASE_HALF = 80
BASE_THICKNESS = 24
LUG_INNER_X = 20
LUG_OUTER_X = 40
LUG_HALF_WIDTH = 40
LUG_HEIGHT = 124
LUG_TOP_RADIUS = 15
LUG_HOLE_Z = 94
LUG_HOLE_RADIUS = 15
MOUNT_HOLE_OFFSET = 65
MOUNT_HOLE_RADIUS = 5
CORNER_RADIUS = 5

base = s3d.extrude("base", s3d.rect(2 * BASE_HALF, 2 * BASE_HALF), BASE_THICKNESS)
s3d.fillet(base, CORNER_RADIUS, edges="side")
profile = s3d.poly([
    (-LUG_HALF_WIDTH, 0), (LUG_HALF_WIDTH, 0), (LUG_HALF_WIDTH, LUG_HEIGHT - LUG_TOP_RADIUS),
    s3d.arc(center=(LUG_HALF_WIDTH - LUG_TOP_RADIUS, LUG_HEIGHT - LUG_TOP_RADIUS), r=LUG_TOP_RADIUS, start=0, end=90),
    (-LUG_HALF_WIDTH + LUG_TOP_RADIUS, LUG_HEIGHT),
    s3d.arc(center=(-LUG_HALF_WIDTH + LUG_TOP_RADIUS, LUG_HEIGHT - LUG_TOP_RADIUS), r=LUG_TOP_RADIUS, start=90, end=180)
])
vertical = s3d.Frame((-LUG_OUTER_X, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
left = s3d.extrude("left ear", profile, LUG_OUTER_X - LUG_INNER_X, on=vertical)
right = s3d.transform(s3d.copy(left), mirror="x")
s3d.join(base, left, right)
s3d.hole(base, 2 * MOUNT_HOLE_RADIUS, depth=BASE_THICKNESS, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
s3d.hole(base, 2 * LUG_HOLE_RADIUS, depth=2 * LUG_OUTER_X, on=s3d.Frame((-LUG_OUTER_X, 0, LUG_HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1)))