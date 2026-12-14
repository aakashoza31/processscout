import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 5
RECESS_WIDTH = 40
RECESS_HEIGHT = 30
RECESS_DEPTH = 2
HOLE_DIAMETER = 3
HOLE_SPACING = 10
HOLE_COUNT = 5
MOUNT_HOLE_DIAMETER = 4
MOUNT_OFFSET = 5
RIB_WIDTH = 5
RIB_HEIGHT = 30
RIB_COUNT = 3
CHAMFER_SIZE = 0.5

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_SIZE, edges="side")
hw = RECESS_WIDTH / 2
hh = RECESS_HEIGHT / 2
profile = s3d.poly([
    (-hw, -hh), (hw, -hh),
    s3d.arc(center=(hw+2.5, -hh+5), r=2.5, start=270, end=90),
    (hw, hh-10),
    s3d.arc(center=(hw+2.5, hh-5), r=2.5, start=270, end=90),
    (-hw, hh),
    s3d.arc(center=(-hw-2.5, hh-5), r=2.5, start=90, end=270),
    (-hw, -hh+10),
    s3d.arc(center=(-hw-2.5, -hh+5), r=2.5, start=90, end=270),
])
# Recess cutter extends downward from the top face.
cutter = s3d.extrude("recess cutter", profile, RECESS_DEPTH)
cutter = s3d.at(cutter, z=PANEL_THICKNESS-RECESS_DEPTH)
s3d.cut(panel, cutter)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH-2*MOUNT_OFFSET, PANEL_HEIGHT-2*MOUNT_OFFSET))