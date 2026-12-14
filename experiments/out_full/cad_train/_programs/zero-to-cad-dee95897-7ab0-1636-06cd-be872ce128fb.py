import sand3d as s3d
BODY_RADIUS = 30
BODY_HEIGHT = 50
SLEEVE_RADIUS = 20
SLEEVE_LENGTH = 15
CLEARANCE_HOLE_RADIUS = 8
WALL_THICKNESS = 4
RIM_CHAMFER_ANGLE = 30
RIM_CHAMFER_DISTANCE = WALL_THICKNESS * 0.6
RIB_HEIGHT = BODY_HEIGHT * 0.6
RIB_WIDTH = BODY_RADIUS * 0.4
RIB_THICKNESS = WALL_THICKNESS * 0.8
MOUNT_HOLE_RADIUS = 3
MOUNT_OFFSET = BODY_RADIUS - WALL_THICKNESS - MOUNT_HOLE_RADIUS - 1
CUTTER_EXTRA_DEPTH = WALL_THICKNESS * 2
LOWER_HEIGHT = BODY_HEIGHT - SLEEVE_LENGTH
INNER_LOWER_HEIGHT = LOWER_HEIGHT - WALL_THICKNESS * 2
INNER_UPPER_HEIGHT = SLEEVE_LENGTH - WALL_THICKNESS * 2
CLEARANCE_DEPTH = BODY_HEIGHT * 2 + CUTTER_EXTRA_DEPTH
MOUNT_HOLE_DEPTH = BODY_HEIGHT + CUTTER_EXTRA_DEPTH

def stepped_cavity(lower_radius, lower_height, upper_radius, upper_height, upper_z):
    lower = s3d.at(s3d.cylinder("lower cavity", lower_radius * 2, lower_height), z=WALL_THICKNESS)
    upper = s3d.at(s3d.cylinder("upper cavity", upper_radius * 2, upper_height), z=upper_z)
    return s3d.join(lower, upper)

body = s3d.cylinder("body", BODY_RADIUS * 2, LOWER_HEIGHT)
sleeve = s3d.at(s3d.cylinder("sleeve", SLEEVE_RADIUS * 2, SLEEVE_LENGTH), z=LOWER_HEIGHT)
s3d.join(body, sleeve)
s3d.chamfer(body, RIM_CHAMFER_DISTANCE, angle=RIM_CHAMFER_ANGLE)
cavity = stepped_cavity(BODY_RADIUS - WALL_THICKNESS, INNER_LOWER_HEIGHT, SLEEVE_RADIUS - WALL_THICKNESS, INNER_UPPER_HEIGHT, LOWER_HEIGHT + WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=RIB_WIDTH / 2, y=BODY_RADIUS - RIB_THICKNESS / 2, z=RIB_HEIGHT / 2)
s3d.join(body, rib)
clearance_tool = s3d.at(s3d.cylinder("clearance tool", CLEARANCE_HOLE_RADIUS * 2, CLEARANCE_DEPTH), y=CLEARANCE_DEPTH / 2, rx=90)
s3d.cut(body, clearance_tool)
mount_tool = s3d.at(s3d.cylinder("mount tool", MOUNT_HOLE_RADIUS * 2, MOUNT_HOLE_DEPTH), y=MOUNT_OFFSET, ry=90, z=BODY_HEIGHT * 0.75)
mount_tool2 = s3d.at(s3d.copy(mount_tool), z=BODY_HEIGHT * 0.25)
s3d.cut(body, mount_tool, mount_tool2)