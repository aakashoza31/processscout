import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_THICKNESS = 5.0
ROLLED_EDGE_RADIUS = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 3.0
CHAMFER_SIZE = 0.15
RIB_WIDTH = 5.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 1.5
RIB_OFFSET = 10.0

cap_outer_radius = CAP_OUTER_DIAMETER / 2
boss_radius = BOSS_DIAMETER / 2
outer_chamfer_radius = cap_outer_radius - CHAMFER_SIZE
outer_chamfer_height = CAP_THICKNESS - CHAMFER_SIZE
boss_top_radius = boss_radius - CHAMFER_SIZE
boss_top_height = CAP_THICKNESS + BOSS_HEIGHT
boss_chamfer_height = boss_top_height - CHAMFER_SIZE

cap = s3d.revolve("cap", [(0, 0), (cap_outer_radius + ROLLED_EDGE_RADIUS, 0), (cap_outer_radius, CAP_THICKNESS / 2), (cap_outer_radius, outer_chamfer_height), (outer_chamfer_radius, CAP_THICKNESS), (boss_radius, CAP_THICKNESS), (boss_radius, boss_chamfer_height), (boss_top_radius, boss_top_height), (0, boss_top_height)])