import sand3d as s3d

WIDTH = 17.5 * 2
LENGTH = 45.5 * 2
EXTRUSION_DEPTH = 60
EXTRUSION_OFFSET = 25
WALL_THICKNESS = 2.5
CUT_RADIUS = 12.5
CUT_HEIGHT = 60

body = s3d.box("HollowBox", WIDTH, LENGTH, EXTRUSION_DEPTH)
s3d.pocket(body, s3d.rect(WIDTH - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), depth=EXTRUSION_DEPTH - WALL_THICKNESS, on=body.face("top"))
s3d.hole(body, CUT_RADIUS * 2, on=s3d.Frame((0, 0, CUT_HEIGHT - EXTRUSION_OFFSET), normal=(1, 0, 0)))