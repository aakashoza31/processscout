import sand3d as s3d
BASE_DIAMETER = 80.0
TOP_DIAMETER = 60.0
DEPTH = 40.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
BASE_PLATE_WIDTH = 90.0
BASE_PLATE_DEPTH = 30.0
BASE_PLATE_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 6.0
RIB_SPACING = 20.0

socket = s3d.cone("socket", BASE_DIAMETER, DEPTH, d2=TOP_DIAMETER)
inner = s3d.at(s3d.cone("inner cutter", BASE_DIAMETER - 2 * WALL_THICKNESS, DEPTH + 2 * (WALL_THICKNESS + FILLET_RADIUS), d2=TOP_DIAMETER - 2 * WALL_THICKNESS), z=-(WALL_THICKNESS + FILLET_RADIUS))
socket = s3d.cut(socket, inner)
plate = s3d.box("base plate", BASE_PLATE_WIDTH, BASE_PLATE_DEPTH, BASE_PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
socket = s3d.join(socket, plate)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), on=s3d.ring(4, BASE_DIAMETER / 2 - WALL_THICKNESS / 2, angle=360))
socket = s3d.join(socket, ribs)
s3d.chamfer(socket, FILLET_RADIUS, angle=30)
