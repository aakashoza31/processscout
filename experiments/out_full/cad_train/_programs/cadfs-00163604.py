import sand3d as s3d

WIDTH = 25.4
DEPTH = WIDTH
HEIGHT = 101.6
CORNER_RADIUS = 6.35

prism = s3d.extrude("Rounded_Rectangular_Prism", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), HEIGHT)
