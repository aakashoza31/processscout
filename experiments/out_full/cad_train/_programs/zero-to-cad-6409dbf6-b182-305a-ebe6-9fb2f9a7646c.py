import sand3d as s3d

LEG1_LEN = 80.0
LEG2_LEN = 60.0
CHANNEL_WIDTH = 30.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 2.0
VENT_WIDTH = 10.0
VENT_DEPTH = 5.0
CHAMFER_DIST = 1.5

outer = s3d.extrude("LChannel", s3d.poly([(-40, -30), (40, -30), (40, 0), (-10, 0), (-10, 30), (-40, 30)]), CHANNEL_HEIGHT)
cavity = s3d.at(s3d.extrude("InnerCavity", s3d.poly([(-38, -28), (38, -28), (38, -2), (-12, -2), (-12, 28), (-38, 28)]), CHANNEL_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.pocket(outer, s3d.rect(VENT_WIDTH, VENT_DEPTH), depth=VENT_DEPTH + WALL_THICKNESS, on=outer.face("top").move(y=-15))
s3d.chamfer(outer, CHAMFER_DIST, edges="side")