import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
HEIGHT = 12.0
SECTOR_ANGLE = 120.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 4.0
TAB_THICKNESS = 3.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

sector = s3d.extrude("Sector", s3d.poly([
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS * math.cos(math.radians(SECTOR_ANGLE)), OUTER_RADIUS * math.sin(math.radians(SECTOR_ANGLE))),
    (INNER_RADIUS * math.cos(math.radians(SECTOR_ANGLE)), INNER_RADIUS * math.sin(math.radians(SECTOR_ANGLE))),
    (INNER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=SECTOR_ANGLE, end=0),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=SECTOR_ANGLE),
]), HEIGHT)
tab = s3d.at(s3d.box("MountingTab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=INNER_RADIUS + TAB_THICKNESS / 2, y=-TAB_WIDTH / 2)
s3d.join(sector, tab)
radial = s3d.Frame((OUTER_RADIUS * math.cos(math.radians(SECTOR_ANGLE / 2)), OUTER_RADIUS * math.sin(math.radians(SECTOR_ANGLE / 2)), HEIGHT / 2), normal=(-math.cos(math.radians(SECTOR_ANGLE / 2)), -math.sin(math.radians(SECTOR_ANGLE / 2)), 0))
s3d.hole(sector, HOLE_DIAMETER, on=radial, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))