import sand3d as s3d

TUBE_LENGTH = 80.0
TUBE_RADIUS = 4.0
BASE_PLATE_WIDTH = 50.0
BASE_PLATE_DEPTH = 40.0
BASE_PLATE_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.3

plate = s3d.extrude("Base plate", s3d.rect(BASE_PLATE_WIDTH, BASE_PLATE_DEPTH, chamfer=CHAMFER_DISTANCE), BASE_PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))

def tube(axis):
    ob = s3d.extrude("Tube", s3d.circle(TUBE_RADIUS * 2), TUBE_LENGTH, both=True)
    s3d.fillet(ob, FILLET_RADIUS, edges="top bottom")
    return s3d.at(ob, **axis)

vertical = tube({})
x_tube = tube({"ry": 90})
y_tube = tube({"rx": 90})
s3d.join(plate, vertical, x_tube, y_tube)