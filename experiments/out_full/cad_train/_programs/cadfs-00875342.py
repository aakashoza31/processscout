import sand3d as s3d
import math

OUTER_RADIUS = 10.0
OVERALL_LENGTH = 50.0
AXIAL_BORE_RADIUS = 6.54
RADIAL_HOLE_RADIUS = 3.55
RADIAL_HOLE_POSITION = -25.0

part = s3d.tube("Part", OUTER_RADIUS * 2, AXIAL_BORE_RADIUS * 2, OVERALL_LENGTH)
part = s3d.at(part, rx=90, z=OUTER_RADIUS)
s3d.hole(part, RADIAL_HOLE_RADIUS * 2, on=s3d.Frame((0, RADIAL_HOLE_POSITION, OUTER_RADIUS), normal=(0, 0, -1), up=(0, 1, 0)))