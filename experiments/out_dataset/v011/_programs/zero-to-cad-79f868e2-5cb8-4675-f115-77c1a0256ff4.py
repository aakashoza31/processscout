import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 20.0
MATERIAL_THICKNESS = 5.0
EXTRUDE_LENGTH = 80.0
FILLET_RADIUS = 2.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 6.0

part = s3d.extrude("L_angle", s3d.poly([(-10, -35), (10, -35), (10, -30), (-5, -30), (-5, 35), (-10, 35)]), EXTRUDE_LENGTH)
s3d.fillet(part, FILLET_RADIUS, edges="side")
pocket = s3d.box("pocket_tool", POCKET_DEPTH + MATERIAL_THICKNESS, POCKET_WIDTH, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=-6, y=-26.5, z=MATERIAL_THICKNESS / 2 + POCKET_HEIGHT / 2)
s3d.cut(part, pocket)
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((0, -32.5, HOLE_OFFSET), normal=(1, 0, 0)), s3d.Frame((0, -32.5, HOLE_OFFSET + HOLE_SPACING), normal=(1, 0, 0))], depth=EXTRUDE_LENGTH + LEG_WIDTH)
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((-7.5, 0, HOLE_OFFSET), normal=(0, 1, 0)), s3d.Frame((-7.5, 0, HOLE_OFFSET + HOLE_SPACING), normal=(0, 1, 0))], depth=EXTRUDE_LENGTH + LEG_WIDTH)