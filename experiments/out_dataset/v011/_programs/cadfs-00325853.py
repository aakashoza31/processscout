import sand3d as s3d

WIDTH = 150
HEIGHT = 600
CORNER_RADIUS = 10
HOLE_RADIUS = 15
HOLE_DEPTH = 50
HOLE_OFFSET = 50
CORNER_SEGMENTS = 16

hole_position = HOLE_OFFSET - WIDTH / 2
body = s3d.extrude("Part", s3d.rect(WIDTH, WIDTH, r=CORNER_RADIUS), HEIGHT)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[(-hole_position, -hole_position), (hole_position, -hole_position), (hole_position, hole_position), (-hole_position, hole_position)])