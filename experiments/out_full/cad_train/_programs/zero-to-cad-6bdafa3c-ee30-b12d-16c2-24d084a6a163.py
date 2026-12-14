import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
RAIL_THICKNESS = 6.0
OUTER_RADIUS = 20.0
FILAMENT_WIDTH = 12.0
FILAMENT_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 60.0
CHAMFER_SIZE = 1.0

rail = s3d.extrude("Rail", s3d.poly([
    (-15, 0),
    (-5, -20),
    s3d.arc(center=(-5, 0), r=OUTER_RADIUS, start=-90, end=90),
    (-5, 6),
    (-15, 6),
]), RAIL_LENGTH)
groove = s3d.at(s3d.box("Filament groove", FILAMENT_WIDTH, FILAMENT_DEPTH + 2 * CHAMFER_SIZE, RAIL_LENGTH + 2 * CHAMFER_SIZE), x=0, y=4, z=-CHAMFER_SIZE)
s3d.cut(rail, groove)
s3d.hole(rail, MOUNT_HOLE_DIAMETER, depth=RAIL_THICKNESS, on=[
    s3d.Frame((-15, 3, 20), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((-15, 3, 80), normal=(1, 0, 0), up=(0, 0, 1)),
])
s3d.chamfer(rail, CHAMFER_SIZE, edges="top bottom")