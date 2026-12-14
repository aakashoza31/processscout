import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
RECESS_RADIUS = 20.0
RECESS_DEPTH = 4.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
EDGE_CLEARANCE = 3.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 30.0
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="all")
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, px=2 * MOUNT_HOLE_OFFSET, py=2 * MOUNT_HOLE_OFFSET))
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH - EDGE_CHAMFER, on=plate.face("bottom"))
central_opening = s3d.at(s3d.cylinder("Central plate clearance", 2 * (RECESS_RADIUS + RIB_THICKNESS), RIB_HEIGHT + 1), z=PLATE_THICKNESS / 2)
plate = s3d.cut(plate, central_opening)
rib_length_x = PLATE_LENGTH - 2 * EDGE_CLEARANCE
rib_length_y = PLATE_WIDTH - 2 * EDGE_CLEARANCE
rib_x = s3d.at(s3d.box("Longitudinal rib", rib_length_x, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.box("Transverse rib", RIB_THICKNESS, rib_length_y, RIB_HEIGHT), z=PLATE_THICKNESS)
ribs_x = s3d.at(rib_x, on=s3d.grid(1, 7, py=RIB_SPACING).move(y=-PLATE_WIDTH / 2 + EDGE_CLEARANCE + 3 * RIB_SPACING))
ribs_y = s3d.at(rib_y, on=s3d.grid(8, 1, px=RIB_SPACING).move(x=-PLATE_LENGTH / 2 + EDGE_CLEARANCE + 3.5 * RIB_SPACING))
ribs = s3d.merge(ribs_x, ribs_y)
s3d.join(plate, ribs)