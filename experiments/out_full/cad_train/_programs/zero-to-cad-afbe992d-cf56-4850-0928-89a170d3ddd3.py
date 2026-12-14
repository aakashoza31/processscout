import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER_SHAFT = 30.0
STEP_DIAMETER = 45.0
COLLAR_WIDTH = 20.0
STEP_HEIGHT = 8.0
CLEARANCE_HOLE_DIA = 8.0
FILLET_RADIUS = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius_shaft = INNER_DIAMETER_SHAFT / 2
step_radius = STEP_DIAMETER / 2
mid_radius = (inner_radius_shaft + outer_radius) / 2
collar = s3d.revolve("Collar", [
    (inner_radius_shaft, 0),
    (inner_radius_shaft, STEP_HEIGHT),
    (step_radius, STEP_HEIGHT),
    (outer_radius, COLLAR_WIDTH),
    (outer_radius, 0),
])
s3d.hole(collar, CLEARANCE_HOLE_DIA, on=s3d.ring(3, mid_radius))
s3d.soften(collar, FILLET_RADIUS, angle=20)