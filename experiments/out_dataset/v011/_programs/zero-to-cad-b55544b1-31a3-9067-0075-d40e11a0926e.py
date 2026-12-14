import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
MATERIAL_THICKNESS = 6.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 4.0
CHAMFER_SIZE = 0.5
THROUGH_HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0

part = s3d.extrude("L_section", s3d.poly([(-10, -10), (10, -10), (10, -4), (-4, -4), (-4, 10), (-10, 10)]), LEG_LENGTH)
s3d.chamfer(part, CHAMFER_SIZE, edges="top")
top_cut = s3d.at(s3d.box("top_cut", NOTCH_WIDTH, MATERIAL_THICKNESS, NOTCH_DEPTH + MATERIAL_THICKNESS), x=0, y=3, z=76)
side_cut = s3d.at(s3d.box("side_cut", NOTCH_WIDTH, NOTCH_DEPTH + MATERIAL_THICKNESS, MATERIAL_THICKNESS), x=-7, y=10, z=10)
s3d.cut(part, top_cut, side_cut)
cb = s3d.at(s3d.cylinder("counterbore_tool", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), x=-10, y=-4, z=6, ry=90)
th = s3d.at(s3d.cylinder("hole_tool", THROUGH_HOLE_DIAMETER, LEG_LENGTH), x=-10, y=-4, z=6, ry=90)
s3d.cut(part, cb, th)