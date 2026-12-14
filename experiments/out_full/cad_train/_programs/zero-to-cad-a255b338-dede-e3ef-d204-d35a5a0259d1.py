import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 8.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 5.0
CORNER_FILLET = 2.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 6.0
MOUNT_HOLE_SPACING = 50.0
MOUNT_HOLE_DIAMETER = 6.0

plate = s3d.extrude("Bracket", s3d.rect(WIDTH, HEIGHT), THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), z=THICKNESS)
plate = s3d.join(plate, rib)
s3d.fillet(plate, CORNER_FILLET, edges="side")
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, THICKNESS + RIB_THICKNESS)))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))