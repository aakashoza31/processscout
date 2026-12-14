import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 5.0
EXTRUDE_HEIGHT = 20.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_OFFSET = 10.0
POCKET_WIDTH = 12.0
RIB_WIDTH = 4.0
RIB_LENGTH = 15.0
RIB_DEPTH = 3.0

profile = s3d.poly([(-40, -40), (40, -40), (40, -35), (-35, -35), (-35, 40), (-40, 40)], chamfer=CHAMFER_SIZE)
part = s3d.extrude("L_bracket", profile, EXTRUDE_HEIGHT)
bottom_tool = s3d.at(s3d.extrude("bottom_pocket_tool", s3d.rect(POCKET_WIDTH, POCKET_WIDTH), THICKNESS / 2), x=-30, y=-30)
s3d.cut(part, bottom_tool)
horizontal_tool = s3d.at(s3d.box("horizontal_rib_tool", RIB_WIDTH, RIB_DEPTH, RIB_LENGTH), x=0, y=-37.5, z=EXTRUDE_HEIGHT / 2 - RIB_LENGTH / 2)
s3d.cut(part, horizontal_tool)
vertical_tool = s3d.at(s3d.box("vertical_rib_tool", RIB_DEPTH, RIB_WIDTH, RIB_LENGTH), x=-37.5, y=0, z=EXTRUDE_HEIGHT / 2 - RIB_LENGTH / 2)
s3d.cut(part, vertical_tool)
horizontal_frames = [s3d.Frame((x, -37.5, EXTRUDE_HEIGHT / 2), normal=(0, -1, 0)) for x in (-30, -15, 0, 15)]
vertical_frames = [s3d.Frame((-37.5, y, EXTRUDE_HEIGHT / 2), normal=(-1, 0, 0)) for y in (-30, -15, 0, 15)]
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS, on=horizontal_frames)
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS, on=vertical_frames)