import sand3d as s3d
import math

OUTER_RADIUS = 45.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 3.0
LIP_REDUCTION = 5.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
VENT_HOLE_DIAMETER = 4.0
VENT_ROWS = 4
VENT_COLS = 4
VENT_SPACING = 12.0
CHAMFER_DIST = 1.0

wall_slope = LIP_REDUCTION / CAP_HEIGHT
offset_z = WALL_THICKNESS / math.sqrt(1 + wall_slope ** 2)
offset_radius = WALL_THICKNESS * math.sqrt(1 + wall_slope ** 2)
inner_bottom_z = offset_z
inner_top_z = CAP_HEIGHT - offset_z
inner_bottom_radius = OUTER_RADIUS - wall_slope * offset_z - offset_radius
inner_top_radius = OUTER_RADIUS - LIP_REDUCTION + wall_slope * offset_z - offset_radius
body = s3d.cone("Cap", OUTER_RADIUS * 2, CAP_HEIGHT, d2=(OUTER_RADIUS - LIP_REDUCTION) * 2)
cavity = s3d.at(s3d.cone("Cavity", inner_bottom_radius * 2, inner_top_z - inner_bottom_z, d2=inner_top_radius * 2), z=inner_bottom_z)
s3d.cut(body, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=0)
s3d.join(body, boss)
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=30)
