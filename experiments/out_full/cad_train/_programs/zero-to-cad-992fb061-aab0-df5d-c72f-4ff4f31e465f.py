import sand3d as s3d

CUBE_SIZE = 80.0
WALL_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 5.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 12.0
RIB_DEPTH = WALL_THICKNESS / 2
CHAMFER_SIZE = 2.0

hole_offset = CUBE_SIZE / 2 - WALL_THICKNESS - 10.0
solid = s3d.extrude("Hollow chamfered cube", s3d.rect(CUBE_SIZE, CUBE_SIZE), CUBE_SIZE, both=True)
solid = s3d.at(solid, z=CUBE_SIZE / 2)
s3d.chamfer(solid, CHAMFER_SIZE)
cavity = s3d.extrude("cavity", s3d.rect(CUBE_SIZE - 2 * WALL_THICKNESS, CUBE_SIZE - 2 * WALL_THICKNESS), CUBE_SIZE - 2 * WALL_THICKNESS, both=True)
cavity = s3d.at(cavity, z=CUBE_SIZE / 2)
s3d.cut(solid, cavity)

x_positive = s3d.Frame((CUBE_SIZE / 2, 0, CUBE_SIZE / 2), normal=(1, 0, 0))
x_negative = s3d.Frame((-CUBE_SIZE / 2, 0, CUBE_SIZE / 2), normal=(-1, 0, 0))
y_positive = s3d.Frame((0, CUBE_SIZE / 2, CUBE_SIZE / 2), normal=(0, 1, 0))
y_negative = s3d.Frame((0, -CUBE_SIZE / 2, CUBE_SIZE / 2), normal=(0, -1, 0))
z_positive = s3d.Frame((0, 0, CUBE_SIZE), normal=(0, 0, 1))
z_negative = s3d.Frame((0, 0, 0), normal=(0, 0, -1))
radius = hole_offset * 2**0.5
hole_frames = (s3d.ring(4, radius, start=45, on=x_positive) + s3d.ring(4, radius, start=45, on=x_negative) + s3d.ring(4, radius, start=45, on=y_positive) + s3d.ring(4, radius, start=45, on=y_negative) + s3d.ring(4, radius, start=45, on=z_positive) + s3d.ring(4, radius, start=45, on=z_negative))
s3d.hole(solid, MOUNT_HOLE_DIAMETER, on=hole_frames)
