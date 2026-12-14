import sand3d as s3d

LEFT = -39.64
RIGHT = 106.41
BOTTOM = -88.89
TOP = 6.36
CORNER_RADIUS = 3.175
DEPTH = 7.7724
PAD_DEPTH = 2.5908

body = s3d.extrude("Frame", s3d.rect(RIGHT - LEFT, TOP - BOTTOM, r=CORNER_RADIUS), DEPTH)
body = s3d.at(body, x=(LEFT + RIGHT) / 2, y=(BOTTOM + TOP) / 2)
s3d.transform(body, x=-(LEFT + RIGHT) / 2, y=-(BOTTOM + TOP) / 2)