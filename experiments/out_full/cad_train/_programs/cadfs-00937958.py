import sand3d as s3d

WIDTH = 396.875
HEIGHT = 317.5
CORNER_RADIUS = 19.05
OFFSET_DISTANCE = 25.4
DEPTH = 19.05

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.at(plate, z=OFFSET_DISTANCE)