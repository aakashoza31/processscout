import sand3d as s3d

WIDTH = 27.02
DEPTH = 31.2
HEIGHT = 16
BORE = 13.2
BEVEL = 2

body = s3d.extrude("nut", s3d.polygon(6, DEPTH), HEIGHT)
body = s3d.at(body, rz=30)
s3d.hole(body, BORE)
