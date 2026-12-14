import sand3d as s3d
import math

NECK_LENGTH = 40.0
NECK_DIAMETER = 20.0
WALL_THICKNESS = 3.0
LIP_LENGTH = 15.0
LIP_ANGLE_DEG = 30.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.0
CENTRAL_HOLE_DIAMETER = 6.0

neck_radius = NECK_DIAMETER / 2
outer_radius = neck_radius + WALL_THICKNESS
lip_outer_radius = outer_radius + LIP_LENGTH * math.tan(math.radians(LIP_ANGLE_DEG))
top_z = NECK_LENGTH + LIP_LENGTH
groove_center_z = NECK_LENGTH + LIP_LENGTH / 2
groove_bottom_z = groove_center_z - GROOVE_WIDTH / 2
groove_top_z = groove_center_z + GROOVE_WIDTH / 2
groove_radius = outer_radius - GROOVE_DEPTH / 2
hole_radius = CENTRAL_HOLE_DIAMETER / 2
slope_height = CHAMFER_SIZE / math.sqrt(1 + math.tan(math.radians(LIP_ANGLE_DEG)) ** 2)
slope_radius = slope_height * math.tan(math.radians(LIP_ANGLE_DEG))
profile = [
    (neck_radius, 0),
    (outer_radius, NECK_LENGTH),
    (lip_outer_radius - slope_radius, top_z - slope_height),
    (lip_outer_radius - CHAMFER_SIZE, top_z),
    (hole_radius, top_z),
    (hole_radius, groove_top_z),
    (groove_radius, groove_top_z),
    (groove_radius, groove_bottom_z),
    (hole_radius, groove_bottom_z),
    (hole_radius, 0),
]
s3d.revolve("parametric_lip", profile)