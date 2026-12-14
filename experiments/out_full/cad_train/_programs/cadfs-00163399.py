import sand3d as s3d

WIDTH = 24.0
HEIGHT = 45.0
DEPTH = 15.0
TOP_FILLET_RADIUS = 5.0
MAIN_HOLE_RADIUS = 5.1
MAIN_HOLE_Y = -9.0
SIDE_HOLE_RADIUS = 1.5
SIDE_HOLE_Y = -9.0
SIDE_HOLE_Z = DEPTH / 2.0

body = s3d.extrude("ParametricBracket", s3d.poly([(-WIDTH / 2, -HEIGHT), (WIDTH / 2, -HEIGHT), (WIDTH / 2, -TOP_FILLET_RADIUS), s3d.arc(center=(WIDTH / 2 - TOP_FILLET_RADIUS, -TOP_FILLET_RADIUS), r=TOP_FILLET_RADIUS, start=0, end=90), (-WIDTH / 2 + TOP_FILLET_RADIUS, 0), s3d.arc(center=(-WIDTH / 2 + TOP_FILLET_RADIUS, -TOP_FILLET_RADIUS), r=TOP_FILLET_RADIUS, start=90, end=180)]), DEPTH)
s3d.hole(body, MAIN_HOLE_RADIUS * 2, on=(0, MAIN_HOLE_Y))
side_tool = s3d.at(s3d.cylinder("side_tool", SIDE_HOLE_RADIUS * 2, WIDTH / 2 + 1), x=-(WIDTH / 2 + 1) / 2, y=SIDE_HOLE_Y, z=SIDE_HOLE_Z, ry=90)
s3d.cut(body, side_tool)