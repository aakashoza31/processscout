import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 30.0
TOP_REDUCTION = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_COUNT = 6
VENT_SLOT_LENGTH = 25.0
CHAMFER_DISTANCE = 1.0
outer_radius = OUTER_DIAMETER / 2
top_radius = (OUTER_DIAMETER - TOP_REDUCTION) / 2
side_slope = (outer_radius - top_radius) / CAP_HEIGHT
offset_radial = WALL_THICKNESS * math.sqrt(1 + side_slope ** 2)
inner_bottom_z = WALL_THICKNESS
inner_top_z = CAP_HEIGHT - WALL_THICKNESS
inner_bottom_radius = outer_radius - side_slope * inner_bottom_z - offset_radial
inner_top_radius = outer_radius - side_slope * inner_top_z - offset_radial
inner_height = inner_top_z - inner_bottom_z
slot_cut_height = CAP_HEIGHT - 5.0 + WALL_THICKNESS * 2
cap = s3d.cone("cap", OUTER_DIAMETER, CAP_HEIGHT, d2=OUTER_DIAMETER - TOP_REDUCTION)
cavity = s3d.at(s3d.cone("cavity", inner_bottom_radius * 2, inner_height, d2=inner_top_radius * 2), z=inner_bottom_z)
s3d.cut(cap, cavity)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(cap, boss)
slots = s3d.at(s3d.box("vent", WALL_THICKNESS * 2, VENT_SLOT_WIDTH, slot_cut_height), z=-slot_cut_height / 2)
slots = s3d.at(slots, on=s3d.ring(VENT_SLOT_COUNT, top_radius))
s3d.cut(cap, slots)
s3d.chamfer(cap, CHAMFER_DISTANCE / 2, angle=1.0)