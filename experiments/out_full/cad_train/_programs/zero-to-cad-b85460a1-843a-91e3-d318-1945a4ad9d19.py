import sand3d as s3d
OUTER_RADIUS = 50.0
THICKNESS = 12.0
CLEARANCE_HOLE_DIA = 20.0
CHAMFER_SIZE = 1.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 4.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_PITCH_RADIUS = 35.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_COUNT = 4
spacer = s3d.cylinder("Spacer", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(spacer, CLEARANCE_HOLE_DIA)
s3d.chamfer(spacer, CHAMFER_SIZE, edges="top", angle=45)
groove_tool = s3d.tube("Groove tool", OUTER_RADIUS * 2, (OUTER_RADIUS-GROOVE_DEPTH)*2, GROOVE_WIDTH)
groove_tool = s3d.at(groove_tool, z=THICKNESS-GROOVE_WIDTH)
s3d.cut(spacer, groove_tool)
s3d.hole(spacer, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_PITCH_RADIUS))
rib = s3d.box("Radial rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS-RIB_WIDTH/2))
s3d.join(spacer, ribs)