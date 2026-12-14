import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
RING_WIDTH = 15.0
WALL_THICKNESS = 5.0
PILOT_BORE_DIAMETER = 6.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 1.5
CHAMFER_ANGLE_DEG = 30
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_OFFSET_Z = 4.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
cut_extra = WALL_THICKNESS
cut_height = RING_WIDTH + 2 * cut_extra
cut_z = -cut_extra
spacer = s3d.cylinder("spacer", OUTER_DIAMETER, RING_WIDTH)
s3d.cut(spacer, s3d.at(s3d.cylinder("inner_cut", INNER_DIAMETER, cut_height), z=cut_z))
s3d.cut(spacer, s3d.at(s3d.cylinder("shell_cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, RING_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
s3d.hole(spacer, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, (outer_radius + inner_radius) / 2))
rib = s3d.at(s3d.box("reinforcement_rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=outer_radius - RIB_THICKNESS / 2, y=RIB_THICKNESS / 2, z=RIB_OFFSET_Z)
s3d.join(spacer, rib)