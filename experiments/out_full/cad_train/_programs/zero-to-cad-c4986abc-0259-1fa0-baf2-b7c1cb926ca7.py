import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = 4.0

outer = s3d.poly([(-38, -30), (38, -30), (40, -28), (40, 28), (38, 30), (-38, 30), (-40, 28), (-40, -28)])
inner = s3d.poly([(-33, -25), (33, -25), (35, -23), (35, 23), (33, 25), (-33, 25), (-35, 23), (-35, -23)])
base = s3d.extrude('plate', outer, BASE_THICKNESS)
frame = s3d.extrude('frame', outer, FRAME_THICKNESS + FRAME_HEIGHT)
s3d.delete(frame)
# Form the full-height outside and cavity by joining frame onto the base, then cutting inside from the top.
frame = s3d.at(s3d.extrude('frame', outer, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
cavity = s3d.at(s3d.extrude('cavity_tool', inner, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(base, cavity)
points = [(37.5, 27.5), (37.5, -27.5), (-37.5, 27.5), (-37.5, -27.5), (0, 27.5), (0, -27.5), (37.5, 0), (-37.5, 0)]
s3d.hole(base, 4.0, depth=HOLE_DEPTH, on=[s3d.Frame((x, y, BASE_THICKNESS + FRAME_HEIGHT)) for x, y in points])