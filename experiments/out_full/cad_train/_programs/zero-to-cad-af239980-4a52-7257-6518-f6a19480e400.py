import sand3d as s3d
OUTER_RADIUS = 45.0
WALL_THICKNESS = 2.0
CHANNEL_HEIGHT = 60.0
SECTOR_ANGLE = 270.0
SCREW_HOLE_DIA = 3.0
HOLE_COUNT = 4
CHAMFER_DISTANCE = 0.5
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
HOLE_SPACING = CHANNEL_HEIGHT / (HOLE_COUNT + 1)
HALF_HEIGHT = CHANNEL_HEIGHT / 2
profile = s3d.poly([
    (INNER_RADIUS, 0),
    (OUTER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=SECTOR_ANGLE),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=SECTOR_ANGLE, end=0),
])
sector = s3d.extrude("Sector", profile, CHANNEL_HEIGHT, both=True)
sector = s3d.transform(sector, rx=90)
tool = s3d.cylinder("hole_tool", SCREW_HOLE_DIA, WALL_THICKNESS + 0.5)
tool = s3d.transform(tool, ry=90)
tools = s3d.at(tool, on=s3d.grid(1, HOLE_COUNT, HOLE_SPACING).move(x=INNER_RADIUS + WALL_THICKNESS / 2 - (WALL_THICKNESS + 0.5) / 2, y=-HALF_HEIGHT + HOLE_SPACING).move(z=0))
s3d.cut(sector, tools)
s3d.chamfer(sector, CHAMFER_DISTANCE, angle=30)
s3d.transform(sector, z=OUTER_RADIUS)