import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 50
THICKNESS = 8
HOLE_DIAMETER = 12
RELIEF_WIDTH = 10
RELIEF_LENGTH = 30
RELIEF_DEPTH = 4
RELIEF_OFFSET = 25
CHAMFER_SIZE = 1
MOUNT_HOLE_DIAMETER = 5
MOUNT_RADIUS = 30

plate = s3d.extrude("plate", s3d.ellipse(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
relief = s3d.poly([(-6, -15), (-5, -16), (5, -16), (6, -15), (6, 15), (5, 16), (-5, 16), (-6, 15)])
s3d.pocket(plate, relief, RELIEF_DEPTH, on=[s3d.Frame((-RELIEF_OFFSET, 0, THICKNESS)), s3d.Frame((RELIEF_OFFSET, 0, THICKNESS))])
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_RADIUS, angle=360))