import sand3d as s3d
import math
BASE_LENGTH = 100.0
BASE_WIDTH = 60.0
TRANSITION_HEIGHT = 30.0
TOP_LENGTH = 80.0
TOP_WIDTH = 40.0
WALL_THICKNESS = 3.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 15.0
VENT_SLOT_SPACING_X = 12.0
VENT_SLOT_SPACING_Y = 20.0
VENT_DEPTH = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COLS = 2
MOUNT_HOLE_ROWS = 2
MOUNT_HOLE_SPACING_X = 40.0
MOUNT_HOLE_SPACING_Y = 20.0
CHAMFER_DISTANCE = 1.0
slope_x = (BASE_LENGTH - TOP_LENGTH) / (2 * TRANSITION_HEIGHT)
slope_y = (BASE_WIDTH - TOP_WIDTH) / (2 * TRANSITION_HEIGHT)
offset_x = WALL_THICKNESS * math.sqrt(1 + slope_x ** 2)
offset_y = WALL_THICKNESS * math.sqrt(1 + slope_y ** 2)
bottom_z = WALL_THICKNESS
top_z = TRANSITION_HEIGHT - WALL_THICKNESS
bottom_l = BASE_LENGTH - 2 * slope_x * bottom_z - 2 * offset_x
bottom_w = BASE_WIDTH - 2 * slope_y * bottom_z - 2 * offset_y
top_l = BASE_LENGTH - 2 * slope_x * top_z - 2 * offset_x
top_w = BASE_WIDTH - 2 * slope_y * top_z - 2 * offset_y
outer = s3d.loft("LoftedShell", s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0), s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=TRANSITION_HEIGHT))
cavity = s3d.loft("Cavity", s3d.at(s3d.rect(bottom_l, bottom_w), z=bottom_z), s3d.at(s3d.rect(top_l, top_w), z=top_z))
s3d.cut(outer, cavity)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=1)
cutter_depth = VENT_DEPTH + WALL_THICKNESS + CHAMFER_DISTANCE
side = s3d.Frame((BASE_LENGTH / 2 - cutter_depth / 2, 0, TRANSITION_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
vents = s3d.at(s3d.box("VentCutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, cutter_depth), on=s3d.grid(3, 2, VENT_SLOT_SPACING_X, VENT_SLOT_SPACING_Y, on=side))
s3d.cut(outer, vents)
roof = s3d.Frame((0, 0, TRANSITION_HEIGHT), normal=(0, 0, 1), up=(0, 1, 0))
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.grid(MOUNT_HOLE_COLS, MOUNT_HOLE_ROWS, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y, on=roof), depth=TRANSITION_HEIGHT + 2 * WALL_THICKNESS)