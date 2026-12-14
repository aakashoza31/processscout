import sand3d as s3d
import math

KNOB_RADIUS = 35
BASE_HEIGHT = 20
THUMB_PAD_LENGTH = 40
THUMB_PAD_WIDTH = 20
THUMB_PAD_HEIGHT = 5
GROOVE_WIDTH = 8
GROOVE_DEPTH = 4
SCREW_HOLE_DIAMETER = 4
CHAMFER_DISTANCE = 1.5
WALL_THICKNESS = 2

knob = s3d.cylinder("knob", 2 * KNOB_RADIUS, BASE_HEIGHT)
pad = s3d.box("thumb_pad", THUMB_PAD_LENGTH, THUMB_PAD_WIDTH, THUMB_PAD_HEIGHT)
pad = s3d.at(pad, y=KNOB_RADIUS, z=BASE_HEIGHT)
s3d.chamfer(pad, CHAMFER_DISTANCE, edges="side")
s3d.join(knob, pad)
groove_height = BASE_HEIGHT - 2 * WALL_THICKNESS
groove_center_x = KNOB_RADIUS / 2
groove_surface_y = math.sqrt(KNOB_RADIUS ** 2 - groove_center_x ** 2)
groove_cutter_depth = 2 * GROOVE_DEPTH
cutter = s3d.box("side_groove", GROOVE_WIDTH, groove_cutter_depth, groove_height)
cutter = s3d.at(cutter, x=groove_center_x, y=groove_surface_y - groove_cutter_depth / 2, z=WALL_THICKNESS)
s3d.cut(knob, cutter)
s3d.hole(knob, SCREW_HOLE_DIAMETER)
