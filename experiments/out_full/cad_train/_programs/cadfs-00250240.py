import sand3d as s3d

WIDTH = 76.2
HEIGHT = 152.4
DEPTH = 25.4
CIRCLE_RADIUS = 12.7

body = s3d.extrude("ExtrudedProfile", s3d.rect(WIDTH, HEIGHT), DEPTH)
ends = s3d.at(s3d.cylinder("CircularProfile", CIRCLE_RADIUS * 2, DEPTH), on=s3d.grid(2, 1, WIDTH, 0))
s3d.join(body, ends)
