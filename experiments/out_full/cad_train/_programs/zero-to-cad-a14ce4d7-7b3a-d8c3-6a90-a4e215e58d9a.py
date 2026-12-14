import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
BASE_HEIGHT = 5.0
DOME_HEIGHT = 15.0
RIM_EXTRA = 2.0
RIM_HEIGHT = 2.0
CAP_THICKNESS = 3.0
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET_Y = 20.0
outer_r = OUTER_DIAMETER / 2
inner_r = outer_r - WALL_THICKNESS
rim_r = outer_r + RIM_EXTRA
top_z = BASE_HEIGHT + RIM_HEIGHT + DOME_HEIGHT
plate = s3d.revolve("WallMountPlate", [(inner_r, 0), (outer_r, 0), (outer_r, BASE_HEIGHT), (rim_r, BASE_HEIGHT), (rim_r, BASE_HEIGHT + RIM_HEIGHT), (inner_r, top_z)])