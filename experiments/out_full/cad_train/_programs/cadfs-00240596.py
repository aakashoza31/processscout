import sand3d as s3d

WIDTH = 746.34
HEIGHT = 1300
THICKNESS = 18
CORNER_RADIUS = 25

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.at(plate, x=0, y=0, z=0, anchor="bottom")