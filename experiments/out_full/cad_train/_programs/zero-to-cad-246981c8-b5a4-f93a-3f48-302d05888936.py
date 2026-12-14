import sand3d as s3d
import math

OUTER_LENGTH = 80
OUTER_WIDTH = 50
OUTER_HEIGHT = 30
WALL_THICKNESS = 4
CENTRAL_HOLE_DIA = 12
RIB_THICKNESS = 3
CHAMFER_DIST = 2
CHAMFER_ANGLE_DEG = 30
MOUNT_HOLE_DIA = 6

outer = s3d.box("enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
s3d.chamfer(outer, CHAMFER_DIST, edges="all")
s3d.hole(outer, CENTRAL_HOLE_DIA)
cavity = s3d.at(s3d.box("cavity", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT), z=0)
s3d.cut(outer, cavity)
rib_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
long_rib = s3d.at(s3d.box("longitudinal rib", RIB_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, rib_height), z=WALL_THICKNESS)
cross_rib = s3d.at(s3d.box("cross rib", OUTER_LENGTH - 2 * WALL_THICKNESS, RIB_THICKNESS, rib_height), z=WALL_THICKNESS)
s3d.join(outer, long_rib, cross_rib)
left = s3d.Frame(origin=(-OUTER_LENGTH / 2, 0, 0), normal=(-1, 0, 0), up=(0, 0, 1)).move(z=OUTER_HEIGHT / 2)
right = s3d.Frame(origin=(OUTER_LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)).move(z=OUTER_HEIGHT / 2)
s3d.hole(outer, MOUNT_HOLE_DIA, on=s3d.grid(1, 2, 0, (OUTER_LENGTH - 2 * WALL_THICKNESS) / 2, on=left))
s3d.hole(outer, MOUNT_HOLE_DIA, on=s3d.grid(1, 2, 0, (OUTER_LENGTH - 2 * WALL_THICKNESS) / 2, on=right))