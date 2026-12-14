import sand3d as s3d

WIDTH = 25.4
HEIGHT = 457.2
OUTER_RADIUS = 5.969
INNER_OFFSET = 2.794
INNER_RADIUS = OUTER_RADIUS - INNER_OFFSET
WALL = INNER_OFFSET
HOLE_RADIUS = 4.064
HOLE_HEIGHT = 381.0

outer = s3d.rect(WIDTH, WIDTH, r=OUTER_RADIUS)
inner_width = WIDTH - 2 * INNER_OFFSET
inner = s3d.rect(inner_width, inner_width, r=INNER_RADIUS)
tube = s3d.extrude("RoundedSquareTube", outer, HEIGHT)
s3d.pocket(tube, inner, depth=HEIGHT, on=tube.face("top"))
s3d.hole(tube, 2 * HOLE_RADIUS, depth=WALL * 2, on=s3d.Frame((0, WIDTH / 2 - WALL / 2, HOLE_HEIGHT), normal=(0, -1, 0), up=(0, 0, 1)))