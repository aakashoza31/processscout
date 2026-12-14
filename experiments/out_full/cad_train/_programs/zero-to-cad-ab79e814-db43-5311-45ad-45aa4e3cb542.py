import sand3d as s3d

CAP_LENGTH = 60.0
SHOULDER_DIA = 55.0
BODY_DIA = 40.0
SHOULDER_LEN = 15.0
WALL_THK = 3.0
HOLE_DIA = 12.0
HOLE_DEPTH = 30.0
COUNTERBORE_DIA = 20.0
COUNTERBORE_DEPTH = 8.0
CHAMFER_SZ = 2.0
HEX_SOCKET_SIDE = 6.0
HEX_SOCKET_DEPTH = 4.0
RELIEF_DIA = 8.0
RELIEF_DEPTH = 5.0

body_len = CAP_LENGTH - SHOULDER_LEN
body_radius = BODY_DIA / 2
shoulder_radius = SHOULDER_DIA / 2
inner_body_radius = body_radius - WALL_THK
inner_shoulder_radius = shoulder_radius - WALL_THK
inner_bottom_z = WALL_THK
inner_top_z = CAP_LENGTH - WALL_THK

part = s3d.revolve("Stepped hollow body", [
    (body_radius - CHAMFER_SZ, 0.0),
    (body_radius, CHAMFER_SZ),
    (body_radius, body_len - CHAMFER_SZ),
    (body_radius + CHAMFER_SZ, body_len),
    (shoulder_radius - CHAMFER_SZ, body_len),
    (shoulder_radius, body_len + CHAMFER_SZ),
    (shoulder_radius, CAP_LENGTH - CHAMFER_SZ),
    (shoulder_radius - CHAMFER_SZ, CAP_LENGTH),
    (inner_shoulder_radius + CHAMFER_SZ, CAP_LENGTH),
    (inner_shoulder_radius, inner_top_z - CHAMFER_SZ),
    (inner_shoulder_radius, body_len + WALL_THK + CHAMFER_SZ),
    (inner_shoulder_radius - CHAMFER_SZ, body_len + WALL_THK),
    (inner_body_radius + CHAMFER_SZ, body_len + WALL_THK),
    (inner_body_radius, body_len + CHAMFER_SZ),
    (inner_body_radius, inner_bottom_z + CHAMFER_SZ),
    (inner_body_radius - CHAMFER_SZ, inner_bottom_z),
])