import sand3d as s3d

WIDTH = 60
LENGTH = 80
HEIGHT = 30
RADIUS = WIDTH / 2
NOTCH_DIAMETER = 18
NOTCH_DEPTH = 8

profile = s3d.poly([(-RADIUS, 0), (RADIUS, 0), s3d.arc(center=(0, 0), r=RADIUS, start=0, end=180)])
body = s3d.extrude("body", profile, LENGTH)
body = s3d.at(body, rx=90)
notch = s3d.at(s3d.cylinder("notch_tool", NOTCH_DIAMETER, NOTCH_DEPTH), y=-LENGTH, z=HEIGHT - NOTCH_DEPTH)
s3d.cut(body, notch)
