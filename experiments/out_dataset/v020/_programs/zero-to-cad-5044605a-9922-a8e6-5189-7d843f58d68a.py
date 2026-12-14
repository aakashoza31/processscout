import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_HEIGHT = 20.0
WALL_THICKNESS = 5.0
INSERT_LENGTH = 60.0
CONE_TIP_RADIUS = 10.0
CONE_HALF_ANGLE = 30.0
ENTRANCE_CHAMFER = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_base_radius = outer_radius - WALL_THICKNESS
cutter_length = INSERT_LENGTH + WALL_THICKNESS
hole_pitch = 2 * (outer_radius - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2)
mold = s3d.box("Mold", OUTER_DIAMETER, OUTER_DIAMETER, BASE_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cylindrical cavity", 2 * inner_base_radius, cutter_length), y=cutter_length, z=BASE_HEIGHT, rx=90)
s3d.cut(mold, cavity)
s3d.chamfer(mold, ENTRANCE_CHAMFER, angle=30)
s3d.hole(mold, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, hole_pitch, hole_pitch))