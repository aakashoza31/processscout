import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_OFFSET = 6.0
HOLE_DIAMETER = 5.0
CORNER_HOLE_OFFSET = 25.0
CHAMFER_DIST = 2.0

base = s3d.extrude("plate", s3d.poly([(-38, -40), (38, -40), (40, -38), (40, 38), (38, 40), (-38, 40), (-40, 38), (-40, -38)]), PLATE_THICKNESS)
frame = s3d.at(s3d.box("frame", PLATE_LENGTH, PLATE_WIDTH, FRAME_HEIGHT), z=PLATE_THICKNESS)
tray = s3d.join(base, frame)
inner = s3d.at(s3d.box("opening", PLATE_LENGTH - 2 * FRAME_OFFSET, PLATE_WIDTH - 2 * FRAME_OFFSET, FRAME_HEIGHT + CHAMFER_DIST), z=PLATE_THICKNESS)
tray = s3d.cut(tray, inner)
s3d.hole(tray, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.ring(4, CORNER_HOLE_OFFSET, angle=360).turn(rz=45))
s3d.hole(tray, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=(0, 0))