import sand3d as s3d

OUTER_DIAMETER = 80.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 3.0
PLATE_THICKNESS = 2.0
SHOULDER_OFFSET = 5.0

outer_radius = OUTER_DIAMETER / 2
boss_radius = BOSS_DIAMETER / 2
outer_shoulder_radius = outer_radius - SHOULDER_OFFSET
lower_plate_height = PLATE_THICKNESS / 2

plate = s3d.revolve("revolved_plate", [(0, 0), (outer_radius, 0), (outer_radius, lower_plate_height), (outer_shoulder_radius, lower_plate_height), (outer_shoulder_radius, PLATE_THICKNESS), (boss_radius, PLATE_THICKNESS), (boss_radius, BOSS_HEIGHT), (0, BOSS_HEIGHT)])