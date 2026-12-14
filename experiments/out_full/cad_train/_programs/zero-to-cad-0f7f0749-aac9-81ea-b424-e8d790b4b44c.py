import sand3d as s3d
import math

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 20.0
GROOVE_ANGLE = 60.0
GROOVE_DEPTH = 8.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
MARGIN = 10.0
HOLE_SPACING = 15.0

GROOVE_WIDTH = 2 * GROOVE_DEPTH * math.tan(math.radians(GROOVE_ANGLE / 2.0))
rail = s3d.extrude("Rail", s3d.poly([(-RAIL_WIDTH/2, 0), (RAIL_WIDTH/2, 0), (RAIL_WIDTH/2, RAIL_HEIGHT), (GROOVE_WIDTH/2, RAIL_HEIGHT), (0, RAIL_HEIGHT-GROOVE_DEPTH), (-GROOVE_WIDTH/2, RAIL_HEIGHT), (-RAIL_WIDTH/2, RAIL_HEIGHT)], chamfer=CHAMFER_SIZE), RAIL_LENGTH)
num_holes = int((RAIL_LENGTH - 2*MARGIN) // HOLE_SPACING) + 1
hole_y = RAIL_HEIGHT - GROOVE_DEPTH/2
hole_frames = [s3d.Frame((RAIL_WIDTH/2, hole_y, (i-(num_holes-1)/2)*HOLE_SPACING + MARGIN), normal=(1,0,0), up=(0,0,1)) for i in range(num_holes)]
s3d.hole(rail, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)