import sand3d as s3d

OUTER_RADIUS = 45
THICKNESS = 5
CENTRAL_HOLE_RADIUS = 8
CENTRAL_HOLE_DEPTH = THICKNESS * 0.8
RIB_COUNT = 8
RIB_WIDTH = 2
RIB_HEIGHT = THICKNESS
RIB_THICKNESS = 1.5
RIB_OVERLAP = 0.2
CHAMFER_DIST = 1
FILLET_RADIUS = 0.5
MOUNT_HOLE_RADIUS = 12
MOUNT_HOLE_DIA = 4

plate = s3d.cylinder("plate", OUTER_RADIUS * 2, THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="top bottom", angle=45)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
s3d.hole(plate, CENTRAL_HOLE_RADIUS * 2, depth=CENTRAL_HOLE_DEPTH, on=(0, 0, THICKNESS))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, x=RIB_THICKNESS / 2 - RIB_OVERLAP, on=s3d.ring(RIB_COUNT, OUTER_RADIUS))
s3d.join(plate, ribs)