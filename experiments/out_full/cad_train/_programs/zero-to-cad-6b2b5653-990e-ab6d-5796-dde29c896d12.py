import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
CORNER_RADIUS = 0.5
CAVITY_LENGTH = 40.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 2.0
DOME_RADIUS = 12.0
DOME_HEIGHT = 8.0
MOUNTING_HOLE_DIA = 4.0
MOUNT_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_EDGE_GAP = 5.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
dome = s3d.at(s3d.dome("Dome", DOME_RADIUS * 2, DOME_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, dome)
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET))
long_ribs = s3d.at(s3d.box("Long ribs", RIB_WIDTH, PLATE_LENGTH - 2 * RIB_EDGE_GAP, RIB_THICKNESS), z=-RIB_THICKNESS)
long_ribs = s3d.at(long_ribs, on=s3d.grid(2, 1, RIB_SPACING, 0))
cross_ribs = s3d.at(s3d.box("Cross ribs", PLATE_WIDTH - 2 * RIB_EDGE_GAP, RIB_WIDTH, RIB_THICKNESS), z=-RIB_THICKNESS)
cross_ribs = s3d.at(cross_ribs, on=s3d.grid(1, 2, 0, RIB_SPACING))
s3d.join(plate, long_ribs, cross_ribs)
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET))
