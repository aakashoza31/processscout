import sand3d as s3d

PAN_LENGTH = 80.0
PAN_WIDTH = 50.0
PAN_HEIGHT = 10.0
DRAIN_HOLE_DIAMETER = 8.0
DRAIN_HOLE_OFFSET = 20.0
CHAMFER_DIST = 0.5

pan = s3d.extrude("Pan", s3d.poly([(-PAN_LENGTH / 2, -PAN_WIDTH / 2), s3d.spline([(-PAN_LENGTH / 2, -PAN_WIDTH / 2), (-PAN_LENGTH / 4, -PAN_WIDTH / 2 + 5.0), (0.0, -PAN_WIDTH / 2 + 3.0), (PAN_LENGTH / 4, -PAN_WIDTH / 2 + 5.0), (PAN_LENGTH / 2, -PAN_WIDTH / 2)]), (PAN_LENGTH / 2, PAN_WIDTH / 2), (-PAN_LENGTH / 2, PAN_WIDTH / 2)]), PAN_HEIGHT)
s3d.hole(pan, DRAIN_HOLE_DIAMETER, on=(-PAN_LENGTH / 2 + DRAIN_HOLE_OFFSET, 0.0))
s3d.chamfer(pan, CHAMFER_DIST, edges="top")