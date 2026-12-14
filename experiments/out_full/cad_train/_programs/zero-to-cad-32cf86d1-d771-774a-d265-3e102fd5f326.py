import sand3d as s3d

OUTER_D = 30
HEIGHT = 70
BORE_D = 10

body = s3d.cylinder("body", OUTER_D, HEIGHT)
s3d.hole(body, BORE_D)
