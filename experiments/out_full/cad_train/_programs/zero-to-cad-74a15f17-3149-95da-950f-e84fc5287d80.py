import sand3d as s3d
LEG_WIDTH = 30.0
HORIZ_LEG_LEN = 80.0
VERT_LEG_LEN = 60.0
THICKNESS = 6.0
CUTOUT_DIAM = 20.0
CUTOUT_OFFSET = 15.0
FILLET_RADIUS = 2.0
BOSS_DIAM = 12.0
BOSS_HEIGHT = 8.0
BOSS_OFFSET = 20.0
MOUNT_HOLE_DIAM = 6.0
MOUNT_SPACING = 30.0
MOUNT_OFFSET = 15.0
bracket = s3d.extrude("LBracket", s3d.poly([(-40, -45), (-10, -45), (-10, -15), (40, -15), (40, 15), (-10, 15), (-10, 45), (-40, 45)]), THICKNESS)
s3d.fillet(bracket, FILLET_RADIUS, edges="side")