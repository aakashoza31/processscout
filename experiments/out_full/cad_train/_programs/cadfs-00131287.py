import sand3d as s3d
import math
BAR_LENGTH = 150.0
BAR_WIDTH = 10.0
BAR_DEPTH = 10.0
DISK_RADIUS = 35.0
DISK_THICKNESS = 2.0
VERTICAL_HOLE_RADIUS = 2.0
VERTICAL_HOLE_Y = -5.0
END_HOLE_RADIUS = 2.5
END_HOLE_DEPTH = 25.0
END_HOLE_Y = 5.0
part = s3d.box("bar", BAR_LENGTH, BAR_WIDTH, BAR_DEPTH)
disk = s3d.at(s3d.cylinder("boss", 2 * DISK_RADIUS, DISK_THICKNESS), z=BAR_DEPTH - DISK_THICKNESS)
s3d.join(part, disk)
s3d.hole(part, 2 * VERTICAL_HOLE_RADIUS, on=(0, VERTICAL_HOLE_Y))
end_hole = s3d.at(s3d.cylinder("end hole tool", 2 * END_HOLE_RADIUS, END_HOLE_DEPTH), x=-BAR_LENGTH / 2 + END_HOLE_DEPTH / 2, y=END_HOLE_Y, z=BAR_DEPTH / 2, ry=90)
s3d.cut(part, end_hole)
s3d.chamfer(part, 0.5, angle=35)
