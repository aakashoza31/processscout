import sand3d as s3d
BODY_DIAMETER = 80.0
BODY_LENGTH = 100.0
STEP_DIAMETER = 40.0
STEP_LENGTH = 30.0
RELIEF_DIAMETER = 45.0
RELIEF_WIDTH = 10.0
MOUNT_FLANGE_DIA = 60.0
MOUNT_FLANGE_THICK = 8.0
PORT_DIA = 20.0
PORT_OFFSET = 30.0
CHAMFER_SIZE = 2.0

body_radius = BODY_DIAMETER / 2
step_radius = STEP_DIAMETER / 2
relief_radius = RELIEF_DIAMETER / 2
mount_flange_radius = MOUNT_FLANGE_DIA / 2
top_step_z = BODY_LENGTH - STEP_LENGTH
relief_bottom_z = top_step_z - RELIEF_WIDTH / 2
relief_top_z = relief_bottom_z + RELIEF_WIDTH
bottom_z = -MOUNT_FLANGE_THICK
section = [
    (0.0, bottom_z),
    (mount_flange_radius - CHAMFER_SIZE, bottom_z),
    (mount_flange_radius, bottom_z + CHAMFER_SIZE),
    (mount_flange_radius, 0.0),
    (body_radius, 0.0),
    (body_radius, BODY_LENGTH - CHAMFER_SIZE),
    (body_radius - CHAMFER_SIZE, BODY_LENGTH),
    (step_radius + CHAMFER_SIZE, BODY_LENGTH),
    (step_radius, BODY_LENGTH - CHAMFER_SIZE),
    (step_radius, relief_top_z),
    (relief_radius, relief_top_z),
    (relief_radius, relief_bottom_z),
    (step_radius, relief_bottom_z),
    (step_radius, top_step_z),
    (0.0, top_step_z),
]
body = s3d.revolve("parametric_body", section)
port_tool = s3d.at(s3d.cylinder("side_port_cutter", PORT_DIA, BODY_DIAMETER + MOUNT_FLANGE_DIA), x=PORT_OFFSET, z=0, rx=90)
s3d.cut(body, port_tool)