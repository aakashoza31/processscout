import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 12.0
FRAME_THICKNESS = 3.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 15.0
VERTICAL_SPACING = HOLE_SPACING * 3 ** 0.5 / 2
RIB_WIDTH = 20.0
RIB_DEPTH = 8.0
RIB_HEIGHT = 4.0
OUTER_CHAMFER = 0.5
INNER_CHAMFER = 0.3

part_height = BASE_THICKNESS + FRAME_HEIGHT
outer = s3d.poly([(-BASE_WIDTH / 2 + OUTER_CHAMFER, -BASE_DEPTH / 2), (BASE_WIDTH / 2 - OUTER_CHAMFER, -BASE_DEPTH / 2), (BASE_WIDTH / 2, -BASE_DEPTH / 2 + OUTER_CHAMFER), (BASE_WIDTH / 2, BASE_DEPTH / 2 - OUTER_CHAMFER), (BASE_WIDTH / 2 - OUTER_CHAMFER, BASE_DEPTH / 2), (-BASE_WIDTH / 2 + OUTER_CHAMFER, BASE_DEPTH / 2), (-BASE_WIDTH / 2, BASE_DEPTH / 2 - OUTER_CHAMFER), (-BASE_WIDTH / 2, -BASE_DEPTH / 2 + OUTER_CHAMFER)])
part = s3d.extrude("tray", outer, part_height)
inner_width = BASE_WIDTH - 2 * FRAME_THICKNESS
inner_depth = BASE_DEPTH - 2 * FRAME_THICKNESS
inner = s3d.poly([(-inner_width / 2 + INNER_CHAMFER, -inner_depth / 2), (inner_width / 2 - INNER_CHAMFER, -inner_depth / 2), (inner_width / 2, -inner_depth / 2 + INNER_CHAMFER), (inner_width / 2, inner_depth / 2 - INNER_CHAMFER), (inner_width / 2 - INNER_CHAMFER, inner_depth / 2), (-inner_width / 2 + INNER_CHAMFER, inner_depth / 2), (-inner_width / 2, inner_depth / 2 - INNER_CHAMFER), (-inner_width / 2, -inner_depth / 2 + INNER_CHAMFER)])
cavity = s3d.extrude("cavity", inner, part_height - BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.cut(part, cavity)
points = [(-22.5, 0), (-7.5, 0), (7.5, 0), (22.5, 0), (-15, VERTICAL_SPACING), (0, VERTICAL_SPACING), (15, VERTICAL_SPACING), (30, VERTICAL_SPACING), (-22.5, 2 * VERTICAL_SPACING), (-7.5, 2 * VERTICAL_SPACING), (7.5, 2 * VERTICAL_SPACING), (22.5, 2 * VERTICAL_SPACING)]
s3d.hole(part, HOLE_DIAMETER, on=points, depth=BASE_THICKNESS)
rib1 = s3d.at(s3d.box("rib1", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=-BASE_WIDTH / 4, z=-RIB_HEIGHT)
rib2 = s3d.at(s3d.box("rib2", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=BASE_WIDTH / 4, z=-RIB_HEIGHT)
s3d.join(part, [rib1, rib2])