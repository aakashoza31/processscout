import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_HEIGHT = 30.0
WALL_THICKNESS = 4.0
CHAMFER_SIZE = 1.0
HOLE_DIAGONAL = 8.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
STAGGER_OFFSET = 6.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_SPACING_X = 30.0
MOUNTING_SPACING_Y = 20.0

INNER_WIDTH = BRACKET_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = BRACKET_HEIGHT - 2 * WALL_THICKNESS
INNER_LENGTH = BRACKET_LENGTH - 2 * WALL_THICKNESS

body = s3d.extrude("bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_HEIGHT)
s3d.at(body, z=0)
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
cavity = s3d.extrude("internal cavity", s3d.rect(INNER_LENGTH, INNER_WIDTH), INNER_HEIGHT)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)

mount_tool = s3d.cylinder("mounting hole tool", MOUNTING_HOLE_DIA, BRACKET_WIDTH + 2 * WALL_THICKNESS)
mount_tools = s3d.at(mount_tool, on=s3d.grid(2, 2, MOUNTING_SPACING_X, MOUNTING_SPACING_Y).turn(rx=90), z=BRACKET_HEIGHT / 2)
s3d.cut(body, mount_tools)

rhombus_tool = s3d.extrude("rhombus aperture tool", s3d.polygon(4, HOLE_DIAGONAL), BRACKET_LENGTH + 2 * WALL_THICKNESS)
rhombus_tool = s3d.at(rhombus_tool, ry=90, rz=45)
rhombus_frames = [s3d.Frame((-BRACKET_LENGTH / 2 - WALL_THICKNESS, -HOLE_SPACING_X / 2 + HOLE_SPACING_X / 2, BRACKET_HEIGHT / 2 - INNER_HEIGHT / 2 + HOLE_SPACING_Y / 2)), s3d.Frame((-BRACKET_LENGTH / 2 - WALL_THICKNESS, -INNER_WIDTH / 2 + HOLE_SPACING_X / 2 + HOLE_SPACING_X, BRACKET_HEIGHT / 2 - INNER_HEIGHT / 2 + HOLE_SPACING_Y / 2 + STAGGER_OFFSET))]
rhombus_tools = s3d.at(rhombus_tool, on=rhombus_frames)
s3d.cut(body, rhombus_tools)