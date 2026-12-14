import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
HEX_ACROSS_FLATS = 40.0
HEX_FRAME_HEIGHT = 12.0
HEX_WALL = 3.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 8.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 30.0
CHAMFER_DIST = 0.8

plate = s3d.extrude("Plate", s3d.poly([(-BASE_LENGTH / 2 + CHAMFER_DIST, -BASE_WIDTH / 2), (BASE_LENGTH / 2 - CHAMFER_DIST, -BASE_WIDTH / 2), (BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DIST), (BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DIST), (BASE_LENGTH / 2 - CHAMFER_DIST, BASE_WIDTH / 2), (-BASE_LENGTH / 2 + CHAMFER_DIST, BASE_WIDTH / 2), (-BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_DIST), (-BASE_LENGTH / 2, -BASE_WIDTH / 2 + CHAMFER_DIST)]), BASE_THICKNESS)
outer_radius = HEX_ACROSS_FLATS / math.sqrt(3)
inner_radius = outer_radius - HEX_WALL
outer_frame = s3d.at(s3d.extrude("Frame", s3d.polygon(6, outer_radius), HEX_FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, outer_frame)
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, inner_radius), HEX_FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(plate, cavity)