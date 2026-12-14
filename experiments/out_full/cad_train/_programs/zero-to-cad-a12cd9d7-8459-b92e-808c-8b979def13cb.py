import sand3d as s3d

CAP_OUTER_DIA = 80.0
CAP_THICKNESS = 12.0
WALL_THICKNESS = 4.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 2.0
VENT_DIA = 6.0
VENT_COUNT = 8

outer_radius = CAP_OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
boss_radius = inner_radius + 0.5
chamfer_start_height = CAP_THICKNESS + BOSS_HEIGHT - CHAMFER_DISTANCE
top_height = CAP_THICKNESS + BOSS_HEIGHT
cavity_clearance = WALL_THICKNESS
cavity_top = top_height - WALL_THICKNESS
cavity_upper_radius = inner_radius - WALL_THICKNESS
vent_circle_radius = outer_radius - WALL_THICKNESS / 2

outer = s3d.revolve("outer", [(0, 0), (outer_radius, 0), (outer_radius, chamfer_start_height), (outer_radius - CHAMFER_DISTANCE, top_height), (0, top_height)])
cavity = s3d.revolve("cavity", [(0, -cavity_clearance), (inner_radius, -cavity_clearance), (inner_radius, CAP_THICKNESS), (cavity_upper_radius, CAP_THICKNESS), (cavity_upper_radius, cavity_top), (0, cavity_top)])
s3d.cut(outer, cavity)
boss = s3d.cylinder("boss", boss_radius * 2, BOSS_HEIGHT)
s3d.join(outer, boss)
s3d.hole(outer, VENT_DIA, depth=top_height + 2 * cavity_clearance, on=s3d.ring(VENT_COUNT, vent_circle_radius))