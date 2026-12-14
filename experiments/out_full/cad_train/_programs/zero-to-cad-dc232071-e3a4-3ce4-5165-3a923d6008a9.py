import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 2.0
HEX_SIDE = 5.0
EDGE_RADIUS = 0.3
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_RADIUS)
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, HEX_SIDE / 2), PLATE_THICKNESS + 2 * EDGE_RADIUS)
hex_tool = s3d.at(hex_tool, z=-EDGE_RADIUS, rz=30)
row_pitch = math.sqrt(3) * HEX_SIDE
hex_frames = s3d.grid(5, 4, 2 * HEX_SIDE, row_pitch, stagger=True) + [s3d.Frame((-2 * HEX_SIDE, 2 * row_pitch, 0)), s3d.Frame((-HEX_SIDE, 2 * row_pitch, 0))]
s3d.cut(plate, s3d.at(hex_tool, on=hex_frames))
hole_frames = [s3d.Frame((-PLATE_WIDTH / 2 + HOLE_OFFSET, -PLATE_HEIGHT / 2 + HOLE_OFFSET, 0)), s3d.Frame((PLATE_WIDTH / 2 - HOLE_OFFSET, -PLATE_HEIGHT / 2 + HOLE_OFFSET, 0)), s3d.Frame((-PLATE_WIDTH / 2 + HOLE_OFFSET, PLATE_HEIGHT / 2 - HOLE_OFFSET, 0)), s3d.Frame((PLATE_WIDTH / 2 - HOLE_OFFSET, PLATE_HEIGHT / 2 - HOLE_OFFSET, 0))]
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)