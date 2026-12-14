import sand3d as s3d

WIDTH = 400.0
HEIGHT = 300.0
CORNER_RADIUS = 75.0
THICKNESS = 5.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)

s3d.hole(plate, 11.0, on=[(-157.86, 0), (-157.86, 0)])