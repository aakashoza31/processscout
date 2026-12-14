import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
SHELL_THICKNESS = 1.0
RIB_THICKNESS = 2.0
RIB_MARGIN = 2.0
HOLE_DIAMETER = 5.0
HOLE_GRID_SPACING = 20.0
HOLE_ROWS = 3
HOLE_COLUMNS = 3
CHAMFER_SIZE = 0.5
CENTRAL_HOLE_DIAMETER = 10.0
SENSOR_SLOT_WIDTH = 5.0
SENSOR_SLOT_LENGTH = 15.0

INNER_DIAMETER = OUTER_DIAMETER - 2 * SHELL_THICKNESS
INNER_RIB_LENGTH = OUTER_DIAMETER / 2 - SHELL_THICKNESS - RIB_MARGIN
RIB_HEIGHT = PLATE_THICKNESS - 2 * SHELL_THICKNESS

plate = s3d.extrude("plate", s3d.polygon(6, OUTER_DIAMETER), PLATE_THICKNESS)
cavity = s3d.at(s3d.extrude("cavity", s3d.polygon(6, INNER_DIAMETER), PLATE_THICKNESS - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(plate, cavity)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, INNER_RIB_LENGTH, RIB_HEIGHT), z=SHELL_THICKNESS)
rib_copies = [s3d.transform(s3d.copy(ribs), rz=angle) for angle in (60, 120, 180, 240, 300)]
s3d.join(plate, ribs, rib_copies)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
slot_depth = SHELL_THICKNESS * 3
face_y = OUTER_DIAMETER / 2 * math.cos(math.pi / 6)
slot = s3d.at(s3d.box("sensor_slot", SENSOR_SLOT_WIDTH, slot_depth, SENSOR_SLOT_LENGTH), y=face_y - slot_depth / 2, z=PLATE_THICKNESS / 2)
s3d.cut(plate, slot)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_GRID_SPACING, HOLE_GRID_SPACING))