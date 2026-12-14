import sand3d as s3d

OUTER_D = 92
INNER_D = 72
HEIGHT = 20
RIM_HOLE_D = 2
CORNER_R = 2
BOTTOM_R = 40

profile = s3d.poly([(INNER_D / 2, 0), (BOTTOM_R, 0), (OUTER_D / 2, HEIGHT / 2), (BOTTOM_R, HEIGHT), (INNER_D / 2, HEIGHT)], fillet=CORNER_R)
ring = s3d.revolve("ring", profile)
s3d.hole(ring, RIM_HOLE_D, on=s3d.ring(4, (OUTER_D + INNER_D) / 4, start=45, on=ring.face("top")), depth=HEIGHT)
