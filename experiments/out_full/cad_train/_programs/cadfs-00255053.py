import sand3d as s3d
import math

DISK_RADIUS = 11.6
DISK_THICKNESS = 1.0
GROOVE_DEPTH = 0.5
GROOVE_WIDTH = 2.0
GROOVE_INNER_RADIUS = 0.9
GROOVE_COUNT = 12
CHAMFER_WIDTH = 0.5
MESH_SEGMENTS = 128

plate = s3d.cylinder("RadialGroovedDisk", 2 * DISK_RADIUS, DISK_THICKNESS)
groove_length = DISK_RADIUS - GROOVE_INNER_RADIUS + 2.0
groove_center_radius = GROOVE_INNER_RADIUS + groove_length / 2.0
cutter_height = GROOVE_DEPTH + 0.2
cutter = s3d.box("GrooveCutter", groove_length, GROOVE_WIDTH, cutter_height)
cutter = s3d.at(cutter, x=groove_center_radius, z=DISK_THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, s3d.at(cutter, on=s3d.ring(GROOVE_COUNT, 0)))
s3d.chamfer(plate, CHAMFER_WIDTH, angle=20.0)