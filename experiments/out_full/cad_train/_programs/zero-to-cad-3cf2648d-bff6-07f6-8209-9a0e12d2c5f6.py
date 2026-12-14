import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 6.0
EDGE_MARGIN = 5.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 2.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 30.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 4.0
FILLET_RADIUS = 1.0

base = s3d.box("Base", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_PITCH_X, HOLE_PITCH_Y))
rib = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.chamfer(rib, FILLET_RADIUS, edges="all", angle=30.0)
triangle_profile = s3d.poly([(-RIB_WIDTH / 4, RIB_THICKNESS / 2), (RIB_WIDTH / 4, RIB_THICKNESS / 2), (0, -RIB_THICKNESS / 2)])
triangle = s3d.extrude("Triangular cut", triangle_profile, RIB_HEIGHT / 2 + HOLE_CLEARANCE)
triangle = s3d.at(triangle, z=RIB_HEIGHT / 2)
s3d.cut(rib, triangle)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(base, rib)