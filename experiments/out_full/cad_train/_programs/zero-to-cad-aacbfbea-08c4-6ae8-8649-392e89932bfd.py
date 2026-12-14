import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 1.5
RIB_HEIGHT = 20.0
RIB_SPACING = 10.0
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_OFFSET = 5.0
CHAMFER_DISTANCE = 2.0

outer = s3d.poly([(-38, -20), (40, -20), (40, 20), (-38, 20), (-40, 18), (-40, -18)])
chute = s3d.extrude("chute", outer, CHUTE_HEIGHT)
inner = s3d.poly([(-36, -18), (38, -18), (38, 18), (-36, 18), (-38, 16), (-38, -16)])
cavity = s3d.at(s3d.extrude("cavity", inner, CHUTE_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(chute, cavity)