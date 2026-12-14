import sand3d as s3d

BASE_HALF_LENGTH = 2159
BASE_HALF_HEIGHT = 762
BASE_DEPTH = 635
UPPER_HALF_LENGTH = 698.5
UPPER_HALF_HEIGHT = 609.6
UPPER_DEPTH = 127
HOLE_RADIUS = 254
HOLE_HALF_STRAIGHT = 254
HOLE_DEPTH = BASE_DEPTH + UPPER_DEPTH + 100

base = s3d.extrude("ParametricSolid", s3d.rect(2 * BASE_HALF_LENGTH, 2 * BASE_HALF_HEIGHT), BASE_DEPTH)
upper = s3d.at(s3d.extrude("Upper", s3d.rect(2 * UPPER_HALF_LENGTH, 2 * UPPER_HALF_HEIGHT), UPPER_DEPTH), z=BASE_DEPTH)
base = s3d.join(base, upper)
capsule = s3d.poly([
    (HOLE_HALF_STRAIGHT, -HOLE_RADIUS),
    s3d.arc(center=(HOLE_HALF_STRAIGHT, 0), r=HOLE_RADIUS, start=-90, end=90),
    (-HOLE_HALF_STRAIGHT, HOLE_RADIUS),
    s3d.arc(center=(-HOLE_HALF_STRAIGHT, 0), r=HOLE_RADIUS, start=90, end=270),
])
cutter = s3d.at(s3d.extrude("ThroughHole", capsule, HOLE_DEPTH), z=-50)
base = s3d.cut(base, cutter)