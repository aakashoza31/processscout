import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 80.0
THICKNESS = 10.0
OUTER_FILLET = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 2.0
RIB_SPACING = 8.0
RIB_COUNT = 8
LATTICE_MARGIN = 5.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 8.0
JUNCTION_FILLET = 0.5

plate = s3d.box("LatticeBracket", OUTER_WIDTH, OUTER_DEPTH, THICKNESS)
s3d.fillet(plate, OUTER_FILLET, edges="top")
hole_offset = OUTER_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, hole_offset * 2, hole_offset * 2))
s3d.chamfer(plate, JUNCTION_FILLET, edges="all")