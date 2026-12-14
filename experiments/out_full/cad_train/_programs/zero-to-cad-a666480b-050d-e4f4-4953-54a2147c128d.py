import sand3d as s3d

OUTER_RADIUS = 20
RAIL_LENGTH = 80
POCKET_WIDTH = 12
POCKET_HEIGHT = 30
POCKET_DEPTH = 8
OUTER_FILLET_RADIUS = 2
HOLE_DIAMETER = 4
HOLE_COUNT = 3
HOLE_MARGIN = 4

body = s3d.cylinder("Rail", 2 * OUTER_RADIUS, RAIL_LENGTH)
s3d.fillet(body, OUTER_FILLET_RADIUS, edges="top bottom")
pocket_tool = s3d.at(s3d.box("Pocket tool", 2 * POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=OUTER_RADIUS - POCKET_DEPTH, z=(RAIL_LENGTH - POCKET_HEIGHT) / 2)
s3d.cut(body, pocket_tool)
hole_pitch = (POCKET_WIDTH - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1)
hole_frames = [s3d.Frame((0, -POCKET_WIDTH / 2 + HOLE_MARGIN + i * hole_pitch, RAIL_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)) for i in range(HOLE_COUNT)]
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)