import sand3d as s3d
import math

BAR_LENGTH = 80.0
BAR_WIDTH = 30.0
BAR_THICKNESS = 10.0
OCTAGON_SIDE = 3.0
HOLE_SPACING = 12.0
CHAMFER_DISTANCE = 2.0

hole_radius = OCTAGON_SIDE / (2 * math.sin(math.pi / 8))
hole_diameter = 2 * hole_radius
bar = s3d.box("chamfered_bar", BAR_WIDTH, BAR_THICKNESS, BAR_LENGTH)
s3d.chamfer(bar, CHAMFER_DISTANCE)
cutter = s3d.extrude("octagonal_cutter", s3d.polygon(8, hole_diameter), BAR_LENGTH + 2 * CHAMFER_DISTANCE)
s3d.cut(bar, s3d.at(cutter, x=-4), s3d.at(s3d.copy(cutter), x=8))