import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
HEIGHT = 60.0
GROOVE_WIDTH = 30.0
GROOVE_DEPTH = 8.0
CHAMFER_DISTANCE = 5.0
HOLE_DIAMETER = 10.0
RIB_HEIGHT = 15.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 4.0
INTERIOR_CHAMFER = 0.5

body = s3d.revolve("Housing", [(40, 0), (40, 55), (35, 60), (29.5, 60), (30, 59.5), (30, 45), (32, 45), (32, 15), (30, 15), (30, 0)])
ribs = s3d.at(s3d.box("InternalRib", RIB_HEIGHT, RIB_THICKNESS, RIB_WIDTH), on=s3d.ring(4, 28), z=24)
s3d.join(body, ribs)