import sand3d as s3d

WIDTH = 119.0498
HEIGHT = 92.075
CORNER_RADIUS = 3.175
EXTRUSION_DEPTH = 57.15
OFFSET_DISTANCE = 25.4

prism = s3d.extrude("Rounded rectangular prism", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), EXTRUSION_DEPTH)
