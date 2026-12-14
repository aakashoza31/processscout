import sand3d as s3d
PULLEY_DIAMETER = 80
PULLEY_WIDTH = 20
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING = 40
INNER_BORE_DIAMETER = 20
GROOVE_DEPTH = 2
GROOVE_WIDTH = 4
base = s3d.cylinder("Pulley", PULLEY_DIAMETER, PULLEY_WIDTH)
# The two shallow axial recesses are centered at z=5 and z=15.
groove = s3d.cylinder("groove cutter", PULLEY_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH)
s3d.cut(base, s3d.at(s3d.copy(groove), z=3), s3d.at(groove, z=13))
s3d.hole(base, INNER_BORE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))