import sand3d as s3d

PLATE_WIDTH = 50.8
PLATE_LENGTH = 330.2
PLATE_THICKNESS = 6.35
OPENING_PITCH = 57.15
OPENING_COUNT = 4
OPENING_LENGTH = 50.8
OPENING_WIDTH = 25.4
OPENING_HOLE_RADIUS = 6.35
END_GROUP_Z = 146.05
END_HOLE_RADIUS = 6.477

plate = s3d.box("Perforated plate", PLATE_THICKNESS, PLATE_WIDTH, PLATE_LENGTH)
cut_tool = s3d.extrude("Opening tool", s3d.ellipse(OPENING_LENGTH, OPENING_WIDTH), PLATE_THICKNESS * 3, both=True)
cut_tool = s3d.at(cut_tool, ry=90)
frames = [s3d.Frame((0, -1, 82.55 + PLATE_LENGTH / 2)), s3d.Frame((0, 1, 82.55 - OPENING_PITCH + PLATE_LENGTH / 2)), s3d.Frame((0, -1, 82.55 - 2 * OPENING_PITCH + PLATE_LENGTH / 2)), s3d.Frame((0, 1, 82.55 - 3 * OPENING_PITCH + PLATE_LENGTH / 2))]
openings = s3d.at(cut_tool, on=frames)
s3d.delete(cut_tool)
plate = s3d.cut(plate, openings)
