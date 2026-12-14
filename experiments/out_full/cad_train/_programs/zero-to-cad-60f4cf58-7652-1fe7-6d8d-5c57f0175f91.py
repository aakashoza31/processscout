import sand3d as s3d
import math

PLATE_THICKNESS = 8.0
HEX_FLAT_TO_FLAT = 80.0
SQUARE_HOLE_SIDE = 30.0
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
CHAMFER_SIZE = 2.0

plate = s3d.extrude("hex_plate", s3d.polygon(6, 2 * HEX_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
square_tool = s3d.extrude("square_tool", s3d.rect(SQUARE_HOLE_SIDE, SQUARE_HOLE_SIDE), PLATE_THICKNESS * 3, both=True)
s3d.cut(plate, square_tool)