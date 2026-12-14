import sand3d as s3d

BORE_DIAMETER = 12.5
OUTER_DIAMETER = 30.0
COLLAR_HEIGHT = 10.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 17.0
CHAMFER = 0.5
SET_SCREW_HOLE_DIA = 3.0
BOSS_DIAMETER = 6.0
BOSS_HEIGHT = 2.0

bore_radius = BORE_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
wall_thickness = outer_radius - bore_radius
lower_outer_radius = bore_radius + 2
upper_height = COLLAR_HEIGHT - wall_thickness
base = s3d.tube("collar lower", lower_outer_radius * 2, BORE_DIAMETER, wall_thickness)
upper = s3d.at(s3d.tube("collar flange", OUTER_DIAMETER, BORE_DIAMETER, upper_height), z=wall_thickness)
s3d.join(base, upper)
slot_center_x = outer_radius - wall_thickness / 2
slot = s3d.at(s3d.box("underside slot tool", SLOT_WIDTH, SLOT_LENGTH, wall_thickness + CHAMFER), x=slot_center_x, z=-(wall_thickness + CHAMFER) / 2)
s3d.cut(base, slot)
s3d.hole(base, SET_SCREW_HOLE_DIA, depth=wall_thickness + CHAMFER, on=(slot_center_x, 0))
boss = s3d.at(s3d.cylinder("bore boss", BOSS_DIAMETER, BOSS_HEIGHT), x=bore_radius)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER, angle=1.0)