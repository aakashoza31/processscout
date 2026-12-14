import sand3d as s3d

SIDE = 30.0
DEPTH = 33.0
CORNER_RADIUS = 1.5
HOLE_RADIUS = 1.5

body = s3d.extrude("Body", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.grid(2, 2, SIDE, SIDE))
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.grid(2, 2, SIDE, SIDE).turn(ry=90).move(z=DEPTH / 2))
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.grid(2, 2, SIDE, SIDE).turn(rx=90).move(z=DEPTH / 2))
s3d.transform(body, x=SIDE / 2, y=SIDE / 2)