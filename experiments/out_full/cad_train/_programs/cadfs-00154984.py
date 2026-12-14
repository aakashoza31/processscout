import sand3d as s3d

BASE_LEFT = -1499.0
BASE_RIGHT = 1501.0
BASE_BOTTOM = -1486.51
BASE_TOP = 1496.2
BASE_THICKNESS = 25.4
BOSS_LEFT = -670.05
BOSS_RIGHT = -233.59
BOSS_BOTTOM = -576.9
BOSS_TOP = 0.0
BOSS_HEIGHT = 152.4
CYLINDER_CENTER_X = -500.94
CYLINDER_CENTER_Y = -316.06
CYLINDER_RADIUS = 136.85
CYLINDER_HEIGHT = 431.8
CAP_LEFT = -475.62
CAP_RIGHT = -558.35
CAP_BOTTOM = -353.32
CAP_TOP = -264.89
CAP_HEIGHT = 25.4

base_width = BASE_RIGHT - BASE_LEFT
base_depth = BASE_TOP - BASE_BOTTOM
base_center_x = (BASE_LEFT + BASE_RIGHT) / 2
base_center_y = (BASE_BOTTOM + BASE_TOP) / 2
boss_width = BOSS_RIGHT - BOSS_LEFT
boss_depth = BOSS_TOP - BOSS_BOTTOM
boss_center_x = (BOSS_LEFT + BOSS_RIGHT) / 2 - base_center_x
boss_center_y = (BOSS_BOTTOM + BOSS_TOP) / 2 - base_center_y
cap_width = abs(CAP_LEFT - CAP_RIGHT)
cap_depth = CAP_TOP - CAP_BOTTOM
cap_center_x = (CAP_LEFT + CAP_RIGHT) / 2 - base_center_x
cap_center_y = (CAP_BOTTOM + CAP_TOP) / 2 - base_center_y

base = s3d.extrude("ParametricSolid", s3d.rect(base_width, base_depth), BASE_THICKNESS)
boss = s3d.at(s3d.extrude("Boss", s3d.rect(boss_width, boss_depth), BOSS_HEIGHT), x=boss_center_x, y=boss_center_y, z=BASE_THICKNESS)
s3d.join(base, boss)
cylinder = s3d.at(s3d.cylinder("Cylinder", 2 * CYLINDER_RADIUS, CYLINDER_HEIGHT), x=CYLINDER_CENTER_X - base_center_x, y=CYLINDER_CENTER_Y - base_center_y, z=BASE_THICKNESS + BOSS_HEIGHT)
s3d.join(base, cylinder)
cap = s3d.at(s3d.extrude("Cap", s3d.rect(cap_width, cap_depth), CAP_HEIGHT), x=cap_center_x, y=cap_center_y, z=BASE_THICKNESS + BOSS_HEIGHT + CYLINDER_HEIGHT)
s3d.join(base, cap)