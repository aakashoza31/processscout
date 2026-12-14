import sand3d as s3d

OUTER_D = 29.99
HEIGHT = 20
BORE_D = 18
BOLT_D = 4
BOLT_RADIUS = 12
LUG_X = 2.5
LUG_Y = 5
LUG_Z = 3

body = s3d.cylinder("body", OUTER_D, HEIGHT)
s3d.hole(body, BORE_D)
s3d.hole(body, BOLT_D, on=s3d.ring(6, BOLT_RADIUS))
lug = s3d.at(s3d.box("lug", LUG_X, LUG_Y, LUG_Z), x=-16.25, y=0, z=8.5)
s3d.join(body, lug)