import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
HEIGHT = 20.0
WALL = 2.0
REAR_FILLET = 4.0
DISPLAY_W = 30.0
DISPLAY_H = 15.0
DISPLAY_DEPTH = WALL + 1.0
LATCH_W = 15.0
LATCH_H = 8.0
LATCH_DEPTH = WALL + 1.0
HOLE_D = 2.0

body = s3d.box("Enclosure", WIDTH, DEPTH, HEIGHT)
s3d.shell(body, WALL, open="top bottom")
s3d.fillet(body, REAR_FILLET, edges="side")
display_tool = s3d.box("Display cutter", DISPLAY_W, WALL + 2 * (DISPLAY_DEPTH - WALL), DISPLAY_H)
display_tool = s3d.at(display_tool, y=DEPTH / 2, z=HEIGHT / 2 - DISPLAY_H / 2)
s3d.cut(body, display_tool)
hole_frames = s3d.grid(2, 2, DEPTH - 2 * WALL, HEIGHT - 2 * WALL, on=s3d.Frame((0, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_D, on=hole_frames, depth=WIDTH + 2 * WALL)
