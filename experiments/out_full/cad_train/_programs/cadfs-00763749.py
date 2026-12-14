import sand3d as s3d

WIDTH = 25.4
HEIGHT = 63.5
DEPTH = 35.56
CORNER_RADIUS = 6.35
END_RADIUS = 5.08
SEGMENTS = 12

body = s3d.extrude("Rounded solid", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
body = s3d.fillet(body, END_RADIUS, edges="top bottom")