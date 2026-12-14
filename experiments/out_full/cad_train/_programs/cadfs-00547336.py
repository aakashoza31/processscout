import sand3d as s3d

BODY_WIDTH = 27.0
BODY_DEPTH = 30.0
BODY_HEIGHT = 54.0
MAIN_BORE_RADIUS = 9.55
CROSS_HOLE_RADIUS = 1.6
CROSS_HOLE_Y = 11.3
CROSS_HOLE_Z = 20.0
HEX_POCKET_RADIUS = 2.85
HEX_POCKET_DEPTH = 3.0

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
s3d.hole(body, 2 * MAIN_BORE_RADIUS)
s3d.hole(body, 2 * CROSS_HOLE_RADIUS, depth=BODY_WIDTH, on=s3d.Frame((0, -CROSS_HOLE_Y, 7), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, 2 * CROSS_HOLE_RADIUS, depth=BODY_WIDTH, on=s3d.Frame((0, CROSS_HOLE_Y, 7), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, 2 * CROSS_HOLE_RADIUS, depth=BODY_WIDTH, on=s3d.Frame((0, -CROSS_HOLE_Y, 47), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, 2 * CROSS_HOLE_RADIUS, depth=BODY_WIDTH, on=s3d.Frame((0, CROSS_HOLE_Y, 47), normal=(1, 0, 0), up=(0, 0, 1)))
hex_profile = s3d.polygon(6, 2 * HEX_POCKET_RADIUS)
s3d.pocket(body, hex_profile, depth=HEX_POCKET_DEPTH, on=s3d.Frame((-BODY_WIDTH / 2, -CROSS_HOLE_Y, 7), normal=(-1, 0, 0), up=(0, 0, 1)))
s3d.pocket(body, hex_profile, depth=HEX_POCKET_DEPTH, on=s3d.Frame((-BODY_WIDTH / 2, CROSS_HOLE_Y, 7), normal=(-1, 0, 0), up=(0, 0, 1)))
s3d.pocket(body, hex_profile, depth=HEX_POCKET_DEPTH, on=s3d.Frame((-BODY_WIDTH / 2, -CROSS_HOLE_Y, 47), normal=(-1, 0, 0), up=(0, 0, 1)))
s3d.pocket(body, hex_profile, depth=HEX_POCKET_DEPTH, on=s3d.Frame((-BODY_WIDTH / 2, CROSS_HOLE_Y, 47), normal=(-1, 0, 0), up=(0, 0, 1)))