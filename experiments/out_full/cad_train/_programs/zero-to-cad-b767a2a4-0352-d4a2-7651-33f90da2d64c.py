import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
THREAD_PITCH = 4.0
THREAD_DEPTH = 1.5
THREAD_LENGTH = 22.0
OR_GROOVE_WIDTH = 3.0
OR_GROOVE_DEPTH = 1.2
OR_GROOVE_POSITION = CAP_HEIGHT - 6.0
SLOT_WIDTH = 2.0
SLOT_HEIGHT = 5.0
CHAMFER_SIZE = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
bottom_thickness = WALL_THICKNESS
cavity_height = CAP_HEIGHT - bottom_thickness - WALL_THICKNESS
cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, cavity_height), z=bottom_thickness)
s3d.cut(cap, cavity)
vent_depth = 2 * WALL_THICKNESS
vent = s3d.at(s3d.box("vent", SLOT_WIDTH, SLOT_HEIGHT, vent_depth), x=outer_radius - WALL_THICKNESS / 2, z=CAP_HEIGHT - vent_depth)
s3d.cut(cap, vent)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)