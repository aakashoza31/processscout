import sand3d as s3d

BASE_RADIUS = 10.0
BASE_BOTTOM = -2.23
BASE_TOP = 2.67
BODY_RADIUS = 5.49
BODY_TOP = 13.87
BOSS_RADIUS = 2.0
TOP_HEIGHT = 17.77

base_thickness = BASE_TOP - BASE_BOTTOM
body_height = BODY_TOP - BASE_TOP
boss_height = TOP_HEIGHT - BODY_TOP
part = s3d.revolve("revolved_parametric_part", [(0, 0), (BASE_RADIUS, 0), (BASE_RADIUS, base_thickness), (BODY_RADIUS, base_thickness), (BODY_RADIUS, base_thickness + body_height), (BOSS_RADIUS, base_thickness + body_height), (BOSS_RADIUS, base_thickness + body_height + boss_height), (0, base_thickness + body_height + boss_height)])