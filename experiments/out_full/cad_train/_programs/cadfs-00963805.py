import sand3d as s3d

HALF_WIDTH = 19.05
HALF_HEIGHT = 44.45
BEAM_LENGTH = 431.8
CORNER_RADIUS = 5.08
HOLE_RADIUS = 1.5875
HOLE_OFFSET = 19.05
DRILL_DEPTH = 38.1

beam = s3d.extrude("beam", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), BEAM_LENGTH)
s3d.hole(beam, 2 * HOLE_RADIUS, depth=DRILL_DEPTH, on=s3d.grid(2, 1, 0, 2 * HOLE_OFFSET).turn(rx=180).move(z=BEAM_LENGTH).move(y=-HOLE_OFFSET))
s3d.hole(beam, 2 * HOLE_RADIUS, depth=DRILL_DEPTH, on=s3d.grid(2, 1, 0, 2 * HOLE_OFFSET).move(y=-HOLE_OFFSET))