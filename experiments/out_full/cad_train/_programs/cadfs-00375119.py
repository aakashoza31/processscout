import sand3d as s3d

LENGTH = 127.0
WIDTH = 50.8
HEIGHT = 25.4
FILLET_RADIUS = 20.24

part = s3d.extrude("FilletedExtrusion", s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2, HEIGHT), (-LENGTH / 2 + FILLET_RADIUS, HEIGHT), s3d.arc(center=(-LENGTH / 2 + FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180)]), WIDTH, both=True)
s3d.transform(part, z=HEIGHT / 2, rx=90)