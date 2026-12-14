import sand3d as s3d

HALF_SIDE = 50.0
SIDE_LENGTH = 2.0 * HALF_SIDE
HOLE_RADIUS = 17.5
CUTTER_LENGTH = SIDE_LENGTH + 2.0 * HOLE_RADIUS

part = s3d.box("Part", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.hole(part, 2.0 * HOLE_RADIUS, on=s3d.Frame((0, 0, SIDE_LENGTH)))
s3d.hole(part, 2.0 * HOLE_RADIUS, on=s3d.Frame((SIDE_LENGTH / 2, 0, SIDE_LENGTH / 2), normal=(1, 0, 0)))
s3d.hole(part, 2.0 * HOLE_RADIUS, on=s3d.Frame((0, SIDE_LENGTH / 2, SIDE_LENGTH / 2), normal=(0, 1, 0)))
