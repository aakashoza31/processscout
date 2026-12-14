import sand3d as s3d
OUTER_WIDTH = 304.8
OUTER_DEPTH = 228.6
HEIGHT = 127
WALL_THICKNESS = 50.8
outer = s3d.rect(OUTER_WIDTH, OUTER_DEPTH)
inner = s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS)
profile = s3d.poly([(-OUTER_WIDTH / 2, -OUTER_DEPTH / 2), (OUTER_WIDTH / 2, -OUTER_DEPTH / 2), (OUTER_WIDTH / 2, OUTER_DEPTH / 2), (-OUTER_WIDTH / 2, OUTER_DEPTH / 2)])
tray = s3d.extrude("ShelledRectangularBlock", profile, HEIGHT)
s3d.pocket(tray, inner, depth=HEIGHT - WALL_THICKNESS, on=tray.face("top"))