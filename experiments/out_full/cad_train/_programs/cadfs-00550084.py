import sand3d as s3d

DEPTH = 103.378

# The five original outline vertices, rounded to 0.01 mm, in sketch order.
OUTLINE = [(-58.41, -42.28), (0, -56.97), (25.53, -2.28), (-8.10, 25.75), (-51.43, 12.76)]
prism = s3d.extrude("Prism", s3d.poly(OUTLINE), DEPTH)
s3d.at(prism, x=16.44, y=15.61)