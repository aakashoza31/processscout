import sand3d as s3d

WIDTH = 2 * 11.43
THICKNESS = 2 * 4.6355
LENGTH = 101.6
HOLE_RADIUS = 1.5
HOLE_SPACING = 16
FIRST_HOLE = 16
HOLE_COUNT = 6

bar = s3d.box("Part", WIDTH, THICKNESS, LENGTH)
hole_frames = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING).turn(rx=90).move(z=FIRST_HOLE + (HOLE_COUNT - 1) * HOLE_SPACING / 2)
s3d.hole(bar, 2 * HOLE_RADIUS, on=hole_frames)