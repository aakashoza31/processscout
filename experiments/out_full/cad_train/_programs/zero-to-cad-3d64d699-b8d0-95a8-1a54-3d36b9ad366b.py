import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 15.0
INLET_RADIUS = 20.0
INLET_LENGTH = 30.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_SPACING_X = 60.0
MOUNT_SPACING_Y = 40.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y))
inlet_profile = s3d.poly([(0, 0), (INLET_RADIUS, 0), (INLET_RADIUS - 5.0, INLET_LENGTH * 0.3), (INLET_RADIUS - 2.0, INLET_LENGTH * 0.6), (0, INLET_LENGTH)])
inlet_tool = s3d.extrude("inlet_cutter", inlet_profile, INLET_LENGTH)
s3d.at(inlet_tool, z=BASE_THICKNESS - INLET_LENGTH)
s3d.cut(base, inlet_tool)
lip_outer = s3d.cylinder("lip_outer", 2 * (INLET_RADIUS + LIP_THICKNESS), LIP_HEIGHT)
lip_inner = s3d.cylinder("lip_inner", 2 * INLET_RADIUS, LIP_HEIGHT)
s3d.at(lip_outer, z=BASE_THICKNESS)
s3d.at(lip_inner, z=BASE_THICKNESS)
s3d.cut(lip_outer, lip_inner)
s3d.join(base, lip_outer)