import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_INITIAL_THICKNESS = 20.0
WALL_THICKNESS = 5.0
CENTRAL_RECESS_RADIUS = 15.0
CENTRAL_RECESS_DEPTH = 12.0
COUNTERSINK_HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
RIB_OFFSET_FROM_CENTER = 12.0
CHAMFER_DISTANCE = 1.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_INITIAL_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
rib_length_y = PLATE_WIDTH - 2 * RIB_OFFSET_FROM_CENTER
rib_center_x = PLATE_LENGTH / 2 + RIB_WIDTH / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length_y, RIB_HEIGHT), x=rib_center_x)
s3d.join(plate, rib)
cavity_width = PLATE_LENGTH - 2 * WALL_THICKNESS
cavity_length = PLATE_WIDTH - 2 * WALL_THICKNESS
cavity_height = PLATE_INITIAL_THICKNESS + WALL_THICKNESS
cavity = s3d.at(s3d.box("cavity", cavity_width, cavity_length, cavity_height), z=WALL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, 2 * CENTRAL_RECESS_RADIUS, depth=CENTRAL_RECESS_DEPTH)
s3d.hole(plate, COUNTERSINK_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y), cbore=(COUNTERSINK_DIAMETER, 0.1))
s3d.chamfer(plate, 0.0)