import sand3d as s3d
import math

PLATE_RADIUS = 45.0
PLATE_THICKNESS = 5.0
HOLE_RADIUS = 15.0
RIB_RADIAL_WIDTH = 8.0
RIB_HEIGHT = 2.5
OUTER_FILLET_RADIUS = 0.5
TAB_LENGTH = 20.0
TAB_WIDTH = 8.0
TAB_THICKNESS = 3.0
TAB_HOLE_RADIUS = 2.5

base = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
s3d.hole(base, 2 * HOLE_RADIUS)
rib = s3d.tube("raised rib", 2 * (HOLE_RADIUS + RIB_RADIAL_WIDTH), 2 * HOLE_RADIUS, RIB_HEIGHT)
s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(base, rib)
tabs = s3d.box("tabs", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS)
tab_frames = s3d.ring(4, PLATE_RADIUS - TAB_LENGTH / 2)
tabs = s3d.at(tabs, on=tab_frames, z=PLATE_THICKNESS)
s3d.join(base, tabs)
s3d.hole(base, 2 * TAB_HOLE_RADIUS, on=tab_frames)
s3d.chamfer(base, OUTER_FILLET_RADIUS, edges="all", angle=15)