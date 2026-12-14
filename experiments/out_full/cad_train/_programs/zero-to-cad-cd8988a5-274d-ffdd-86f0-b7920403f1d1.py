import sand3d as s3d

OUTER_D = 39.99
HEIGHT = 20
BORE_D = 15
NOTCH_D = 4
NOTCH_RADIUS = 18.5

part = s3d.cylinder("hub", OUTER_D, HEIGHT)
s3d.hole(part, BORE_D)
s3d.hole(part, NOTCH_D, on=s3d.ring(4, NOTCH_RADIUS, start=45))