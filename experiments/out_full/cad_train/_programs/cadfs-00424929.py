import sand3d as s3d

ROD_RADIUS = 19.05
ROD_LENGTH = 914.4
CHAMFER_WIDTH = 1.5875
END_RADIUS = ROD_RADIUS - CHAMFER_WIDTH
GROOVE_DEPTH = 38.1
GROOVE_CENTER_X = 17.4752
GROOVE_CENTER_Z = -292.1
GROOVE_RADIUS = 12.7

rod = s3d.revolve("rod", [(0, 0), (END_RADIUS, 0), (ROD_RADIUS, CHAMFER_WIDTH), (ROD_RADIUS, ROD_LENGTH - CHAMFER_WIDTH), (END_RADIUS, ROD_LENGTH), (0, ROD_LENGTH)])
rod = s3d.at(rod, z=-ROD_LENGTH / 2)
groove = s3d.poly([
    (-GROOVE_RADIUS, 0),
    s3d.arc(center=(0, 0), r=GROOVE_RADIUS, start=180, end=360),
    (GROOVE_RADIUS, 0),
])
tool = s3d.extrude("groove cutter", groove, GROOVE_DEPTH, both=True)
tool = s3d.at(tool, x=GROOVE_CENTER_X, z=GROOVE_CENTER_Z, rx=90)
s3d.cut(rod, tool)