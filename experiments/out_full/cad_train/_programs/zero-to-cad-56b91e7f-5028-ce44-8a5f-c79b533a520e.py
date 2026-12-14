import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 60.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
PILOT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_EDGE = 10.0
VENT_WIDTH = 30.0
VENT_HEIGHT = 10.0
VENT_DEPTH = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mount_offset = outer_radius - MOUNT_HOLE_EDGE - MOUNT_HOLE_DIAMETER / 2
part = s3d.cylinder("Part", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.tube("upper cavity", OUTER_DIAMETER, inner_radius * 2, HEIGHT / 2), z=HEIGHT / 2)
s3d.cut(part, cavity)
s3d.fillet(part, FILLET_RADIUS, edges="all")
s3d.hole(part, PILOT_HOLE_DIAMETER)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, mount_offset * 2, mount_offset * 2))
vent = s3d.box("vent tool", VENT_WIDTH, VENT_HEIGHT, VENT_DEPTH + 2)
s3d.cut(part, vent)