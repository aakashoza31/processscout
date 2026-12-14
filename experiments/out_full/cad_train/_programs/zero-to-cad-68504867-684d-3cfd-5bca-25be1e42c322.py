import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 10.0
CHAMFER_DIST = 1.0

plate = s3d.extrude("XMountSocket", s3d.poly([(-40, -30), (40, -30), (40, -18), (35, -18), (35, 30), (-40, 30)], chamfer=CHAMFER_DIST), BASE_HEIGHT)