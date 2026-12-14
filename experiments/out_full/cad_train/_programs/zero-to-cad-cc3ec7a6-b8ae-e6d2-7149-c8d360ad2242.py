import sand3d as s3d
LEG_LENGTH = 80.0
LEG_THICKNESS = 6.0
EXTRUSION_DEPTH = 20.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 4.0
POCKET_DEPTH = 4.0
POCKET_OFFSET_X = 5.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 30.0
HOLE_EDGE_OFFSET = 4.0
FILLET_RADIUS = 0.2

part = s3d.extrude("Part", s3d.poly([(-40, -40), (-34, -40), (-34, -34), (40, -34), (40, 40), (-40, 40)]), EXTRUSION_DEPTH)
hole_frames = [s3d.Frame((-37, -15, 10), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-37, 15, 10), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)