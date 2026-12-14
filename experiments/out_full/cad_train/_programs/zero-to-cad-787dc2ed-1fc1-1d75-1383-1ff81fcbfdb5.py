import sand3d as s3d

OUTER_D = 30
HEIGHT = 80
BORE_D = 16

part = s3d.extrude("sleeve", s3d.circle(OUTER_D), HEIGHT)
s3d.hole(part, BORE_D)
