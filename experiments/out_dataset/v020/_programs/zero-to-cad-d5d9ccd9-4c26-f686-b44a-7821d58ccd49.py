import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
HEIGHT = 30.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 6.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 1.0
RIB_CENTER_OFFSET = OUTER_DIAMETER / 2 - RIB_THICKNESS / 2 - 2.0
base = s3d.tube("base", OUTER_DIAMETER, INNER_DIAMETER, HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(2, RIB_CENTER_OFFSET, start=0, angle=180), z=HEIGHT)
s3d.join(base, ribs)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(2, RIB_CENTER_OFFSET, start=0, angle=180))
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")