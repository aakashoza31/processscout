import sand3d as s3d
import math

WIDTH = 70.0
DEPTH = 20.0
HEIGHT = 12.0
TAPER_ANGLE = 15.0
CHAMFER = 0.8
TOP_FILLET = 1.5
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 9.0
CBORE_DEPTH = 4.0
HOLE_X = 0.0
HOLE_Y = 10.0

top_width = WIDTH - 2 * HEIGHT * math.tan(math.radians(TAPER_ANGLE))
wedge = s3d.extrude("Wedge", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (top_width / 2, HEIGHT), (-top_width / 2, HEIGHT)]), DEPTH)
s3d.chamfer(wedge, CHAMFER)
s3d.fillet(wedge, TOP_FILLET, edges="top")
s3d.hole(wedge, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y), cbore=(CBORE_DIAMETER, CBORE_DEPTH))