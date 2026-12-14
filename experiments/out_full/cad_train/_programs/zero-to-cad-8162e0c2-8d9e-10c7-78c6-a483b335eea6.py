import sand3d as s3d

OUTER_DIA = 60.0
CAP_HEIGHT = 30.0
WALL_THK = 4.0
CHAMFER = 2.0
THREAD_DIA = 40.0
THREAD_PITCH = 2.0
THREAD_LENGTH = 20.0
CLEARANCE = 0.2

outer_radius = OUTER_DIA / 2
inner_radius = outer_radius - WALL_THK
hole_dia = THREAD_DIA + 2 * CLEARANCE
hole_radius = hole_dia / 2
floor_thk = WALL_THK
outer_chamfer_z = CAP_HEIGHT - CHAMFER
inner_chamfer_z = CAP_HEIGHT - CHAMFER

cap = s3d.revolve("cap", [
    (hole_radius, 0),
    (outer_radius, 0),
    (outer_radius, outer_chamfer_z),
    (outer_radius - CHAMFER, CAP_HEIGHT),
    (inner_radius, inner_chamfer_z),
    (inner_radius, floor_thk),
    (hole_radius, floor_thk),
])