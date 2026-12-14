import sand3d as s3d
import math

PLATE_SIZE = 80.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 3.0
VENT_HOLE_DIAMETER = 5.0
VENT_COLS = 3
VENT_ROWS = 2
VENT_SPACING_Y = 35.0
VENT_SPACING_Z = 4.0
EDGE_CHAMFER = 0.5

INNER_SIZE = PLATE_SIZE - 2 * WALL_THICKNESS
INNER_TOP = PLATE_THICKNESS - WALL_THICKNESS
INNER_CHAMFER = EDGE_CHAMFER + WALL_THICKNESS * (math.sqrt(2) - 1)
part = s3d.extrude("Ventilated_Plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity_Cutter", s3d.rect(INNER_SIZE, INNER_SIZE, chamfer=INNER_CHAMFER), INNER_TOP), z=0)
s3d.cut(part, cavity)
side = s3d.Frame(origin=(PLATE_SIZE / 2, 0, PLATE_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(part, VENT_HOLE_DIAMETER, depth=WALL_THICKNESS, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_Y, VENT_SPACING_Z, on=side))