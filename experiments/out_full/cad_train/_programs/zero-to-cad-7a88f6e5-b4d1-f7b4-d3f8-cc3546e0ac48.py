import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 4.0
PLATE_CORNER_RADIUS = 2.0
V_NOTCH_WIDTH = 30.0
V_NOTCH_DEPTH = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNTERSUNK_DIAMETER = 9.0
MOUNT_HOLE_DEPTH = 5.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 5.0
FILLET_RADIUS = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
rib_center_x = -PLATE_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), x=rib_center_x)
s3d.join(plate, rib)
notch = s3d.extrude("notch", s3d.poly([(-V_NOTCH_WIDTH / 2, 0), (0, -V_NOTCH_DEPTH), (V_NOTCH_WIDTH / 2, 0)]), PLATE_THICKNESS + 2 * PLATE_THICKNESS, both=True, on=s3d.Frame((0, 0, 0)))
s3d.cut(plate, notch)
hole_center_x = -PLATE_WIDTH / 2 + RIB_OFFSET + MOUNT_HOLE_DIAMETER
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=(hole_center_x, 0), depth=MOUNT_HOLE_DEPTH, csk=(MOUNT_HOLE_COUNTERSUNK_DIAMETER, 90))
s3d.fillet(plate, FILLET_RADIUS, edges="all")