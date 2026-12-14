import sand3d as s3d

OUTER_RADIUS = 381.0
INNER_RADIUS = 355.6
TUBE_LENGTH = 3048.0
END_CHAMFER_WIDTH = 24.13
HOLE_DEPTH = 25.4

tube = s3d.tube("Tube", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, TUBE_LENGTH)
tube = s3d.at(tube, rx=90, y=TUBE_LENGTH / 2, z=OUTER_RADIUS)
s3d.chamfer(tube, END_CHAMFER_WIDTH, angle=80)
for y, radius in [(304.8, 31.75), (1219.2, 76.2), (0.0, 31.75), (-914.4, 101.6)]:
    cutter = s3d.cylinder("Top cutter", 2 * radius, HOLE_DEPTH + 2)
    cutter = s3d.at(cutter, y=y, z=2 * OUTER_RADIUS - HOLE_DEPTH / 2 - 1)
    s3d.cut(tube, cutter)
for y, z_offset, radius in [(1219.2, 0.0, 76.2), (812.8, 203.2, 50.8), (1016.0, 203.2, 50.8), (-914.4, 0.0, 101.6)]:
    radial_surface_x = (OUTER_RADIUS ** 2 - z_offset ** 2) ** 0.5
    cutter = s3d.cylinder("Side cutter", 2 * radius, HOLE_DEPTH + 2)
    cutter = s3d.at(cutter, ry=90, x=radial_surface_x - HOLE_DEPTH / 2 + 1, y=y, z=OUTER_RADIUS + z_offset)
    s3d.cut(tube, cutter)