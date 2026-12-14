import sand3d as s3d

KNOB_LENGTH = 60
KNOB_RADIUS = 15
KNOB_THICKNESS = 30
WALL_THICKNESS = 2
HOLE_DIAMETER = 6
CHAMFER_DIST = 1
RIB_WIDTH = 6
RIB_DEPTH = 4
RIB_SPACING = 12

profile = s3d.poly([
    (-KNOB_RADIUS, 0),
    (KNOB_RADIUS, 0),
    (KNOB_RADIUS, KNOB_THICKNESS),
    s3d.arc(center=(0, KNOB_THICKNESS), r=KNOB_RADIUS, start=0, end=180),
    (-KNOB_RADIUS, KNOB_THICKNESS),
])
knob = s3d.extrude("Knob", profile, KNOB_LENGTH)
knob = s3d.at(knob, rx=90, y=KNOB_LENGTH / 2)
s3d.hole(knob, HOLE_DIAMETER, on=s3d.Frame((0, -KNOB_LENGTH / 2, KNOB_THICKNESS / 2), normal=(0, -1, 0)))
recess_tool = s3d.box("Crown recess tool", RIB_WIDTH, RIB_DEPTH, RIB_DEPTH)
recesses = s3d.at(recess_tool, on=s3d.grid(2, 1, RIB_SPACING), z=KNOB_THICKNESS + KNOB_RADIUS - RIB_DEPTH)
s3d.cut(knob, recesses)