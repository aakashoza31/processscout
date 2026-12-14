import sand3d as s3d

LENGTH = 65
WIDTH = 42
HEIGHT = 9
OFFSET_DISTANCE = 25
FILLET_RADIUS = 2

plate = s3d.extrude("RoundedExtrusion", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), HEIGHT)
